import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro407|1'
F(K,
interp="หญิง 35 ปี มี<b>ก้อนดอกกะหล่ำ 2 cm ที่ cervix และกำลังเลือดออก</b> → สงสัย invasive cancer ถามขั้นถัดไป ต้องเลือกวิธีที่ได้พยาธิ<b>โดยไม่รบกวนการกำหนด stage</b> และไม่ทำให้เลือดออกเพิ่ม",
why="ก้อนที่เห็นชัดและเลือดออกเองต้องคิดว่าเป็น <b>invasive cervical cancer</b> ก่อน · <b>Punch biopsy</b> ใช้คีมตัดชิ้นเล็กจากขอบก้อน ทำได้ทันทีที่ OPD แล้วกดหรือป้าย <b>Monsel solution</b> ห้ามเลือด · ก้อน 2 cm ถ้าเป็นมะเร็งและอยู่แค่ cervix จะเป็น <b>FIGO IB1 (≤2 cm)</b> ซึ่งรักษาด้วย radical hysterectomy หรือ radical trachelectomy ในคนที่ยังต้องการบุตร การตัดก้อนหรือมดลูกออกก่อนจึงทำให้<b>เสียโอกาสรักษาที่ถูกแบบ</b>",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ล้อมกรอบ Punch biopsy และจดว่า <b>\"CA cervix ถ้ามี Gross lesion → Biopsy ได้เลย\"</b>",
wrong={
"A":"Simple hysterectomy ก่อนรู้พยาธิอาจ<b>ตัดผ่านเนื้องอก</b> ขอบไม่พอ และต้องฉายแสงตามหลัง — จะถูกถ้าเป็นหญิง 48 ปี มีบุตรพอแล้ว ผล cone เป็น SCC <b>IA1 ไม่มี LVSI</b> และไม่มีก้อนให้เห็น",
"C":"ตัดก้อนออกทั้งหมดเสี่ยง<b>ตกเลือด</b>จากเส้นเลือดเนื้องอก และทำลายขอบเขตที่ใช้วัดขนาดเพื่อ stage — จะถูกถ้าเป็นหญิง 45 ปี พบ<b>ติ่งเรียบนิ่ม มีก้านเล็ก</b> 1 cm ยื่นจาก os ซึ่งบิดออกได้ทั้งอัน",
"D":"Cytology ในก้อนที่เลือดออกมี<b>เลือดและ necrosis บดบัง</b> จึงลบลวงได้ และยังต้องตัดชิ้นเนื้ออยู่ดี — จะถูกถ้าเป็นหญิง 35 ปี <b>cervix เรียบปกติ</b> ไม่มีเลือดออก มาคัดกรองในที่ที่ไม่มี HPV test",
"E":"LEEP ใช้ห่วงไฟฟ้าตัด transformation zone เพื่อรักษา <b>CIN 2–3</b> ทำบนก้อนมะเร็งจะเลือดออกมากและได้ขอบเป็นโรค — จะถูกถ้าเป็นหญิง 35 ปี ไม่มีก้อน ชิ้นเนื้อจาก colposcopy เป็น <b>CIN 3</b>"},
trap="คำว่า <b>active bleeding</b> ดึงให้เลือกตัดก้อนหรือตัดมดลูกเพื่อหยุดเลือด — เลือดจากก้อนมะเร็งคุมด้วย <b>packing, Monsel หรือฉายแสง</b> ส่วนขั้นที่ขาดไม่ได้คือพยาธิ และ<b>ขนาดเล็กไม่ได้แปลว่าตัดออกได้เลย</b>",
summary=[
"Gross lesion ที่ cervix → <b>punch biopsy</b> แม้กำลังเลือดออก โดยเตรียม Monsel และ packing ไว้",
"เลือดออกมากจากก้อนมะเร็ง: <b>vaginal packing, tranexamic acid, ให้เลือด</b> แล้วพิจารณาฉายแสงหรือ embolization",
"ก้อน cauliflower ที่ไม่ใช่มะเร็ง: <b>condyloma acuminata (HPV 6, 11)</b> แต่ที่ cervix ต้องตัดชิ้นเนื้อก่อน",
"IA1 ไม่มี LVSI → <b>simple hysterectomy หรือ cone</b>; IA2–IB2, IIA1 → <b>radical hysterectomy + ต่อมน้ำเหลือง</b> (≤2 cm เสี่ยงต่ำใช้ simple ได้ตาม SHAPE 2024)",
"IB3 และ IIA2 ถึง IVA → <b>concurrent chemoradiation</b>; IVB → systemic therapy",
"เกณฑ์ขนาดของ IB: <b>IB1 ≤2, IB2 &gt;2–4, IB3 &gt;4 cm</b>",
"ต้องการมีบุตร + ก้อน ≤2 cm + ไม่ลามต่อมน้ำเหลือง → <b>radical trachelectomy</b> เป็นทางเลือก"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ NCCN · ลายมือเรื่องรักษาที่เขียน \"IA1–IIIC → CCRT\" <b>น่าจะจดคลาด</b> เพราะ IA1 เพิ่งเขียนว่าผ่าตัด ที่ถูกคือ IB3 และ IIA2 ถึง IVA ให้ CCRT",
mnemonic="<b>\"ก้อนเลือดออก: หยิบชิ้นเล็ก ห้ามตัดก้อนใหญ่\"</b>",
guide="NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); FIGO staging of carcinoma of the cervix uteri (2018); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 30 ปี ยังไม่มีบุตร SCC 1.5 cm จำกัดที่ cervix ต่อมน้ำเหลืองปกติ → <b>radical trachelectomy</b>",
"หญิง 35 ปี SCC 3 cm จำกัดที่ cervix มีบุตรพอแล้ว → <b>radical hysterectomy + pelvic lymphadenectomy</b>",
"หลัง punch biopsy เลือดซึมจากฐานแผล → <b>กดและป้าย Monsel solution</b>",
"SCC ที่ cervix ลามถึงเยื่อบุกระเพาะปัสสาวะ → <b>stage IVA</b> ให้ CCRT"])
R(K,rec='ตัวพิมพ์: "1. ญ 35 ปี มี เจอ cauliflower mass 2 cm ที่ cervix และมี active bleeding ทำอะไรต่อดี" · ช้อย: 1. Cytology · 2. Punch biopsy · 3. Remove the mass · 4. LEEP · 5. Hysterectomy · ไม่มีลายมือหรือไฮไลต์',
key_='ลายมือเขียวบนสุด: <b>"key : CA cervix ถ้ามี Gross lesion → Biopsy ได้เลย."</b> · ตัวพิมพ์: โจทย์และช้อยเดียวกัน · กรอบแดงรอบ <b>"2. Punch biopsy"</b> = คำตอบ · ลายมือข้างช้อย: "LEEP : ทำใน CIN" · "Hysterectomy × [อ่านไม่ชัด] ในมดลูก" · ลายมือ "Note : CA cervix Tx. IA1 → Hysterectomy · IA2–IIA1 → Radical Hystere[ctomy] + LN dissection · IA1–IIIC → CCRT · IVB → Chemo" (ถอดตามที่เขียน) · รูปที่แปะใต้หัวข้อ "Cauliflower like mass": ซ้าย CA Cervix (ก้อนเนื้อขรุขระมีเลือด) พร้อมเครื่องหมายถูก "Cervix" และ "Active bleeding"; ขวา Condyloma acuminata (ตุ่มสีน้ำตาลม่วงผิวขรุขระที่ผิวหนัง) ลายมือกำกับ "Low risk HPV"')
T(K,['Cervix','Onco'])

K='SI133|Ro407|4'
Wq=("ถามว่า <b>HPV 16</b> สัมพันธ์กับมะเร็งปากมดลูกชนิดเซลล์ใดมากที่สุด → ต้องแยก HPV 16 กับ HPV 18 และแยกคำถาม <b>\"ชนิดเชื้อที่พบบ่อยสุดในโรค\"</b> ออกจาก \"โรคที่เชื้อนั้นชอบทำ\"")
F(K,
interp=Wq,
why="HPV 16 ชอบติดเชื้อที่ <b>squamous metaplasia ของ transformation zone</b> สร้าง <b>E6 ทำลาย p53</b> และ <b>E7 จับ RB</b> ทำให้เซลล์แบ่งตัวไม่หยุด แล้วเดินตามเส้นทาง CIN 2–3 → <b>squamous cell carcinoma (SCC)</b> · พบ HPV 16 ใน SCC ราว <b>55–60%</b> และ SCC เองคิดเป็นราว 70–80% ของมะเร็งปากมดลูก · HPV 18 พบเป็น<b>สัดส่วนสูงกว่าในกลุ่ม glandular</b> (AIS, adenocarcinoma) เมื่อเทียบกับใน SCC แม้ HPV 16 จะยังพบบ่อยในกลุ่มนั้นด้วย",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ล้อมกรอบ <b>\"Squamous CA\"</b> และเขียน HPV 18 ไว้หลัง adenocarcinoma",
wrong={
"B":"Glandular dysplasia/AIS เป็น<b>รอยโรคก่อนมะเร็งของเซลล์ต่อม</b> ไม่ใช่ชนิดมะเร็ง แม้พบ HPV 16 ได้บ่อยในรอยโรคนี้ — จะถูกถ้าเป็นหญิง 34 ปี ผล AGC แล้ว cone พบ<b>เซลล์ต่อมผิดปกติที่ยังไม่ทะลุ basement membrane</b>",
"C":"Adenocarcinoma มี HPV 16 ได้ราวหนึ่งในสามถึงครึ่ง แต่เป็นชนิดที่ <b>HPV 18 มีสัดส่วนเด่นขึ้น</b>เมื่อเทียบกับ SCC — จะถูกถ้าเป็นการจับคู่ของหญิง 40 ปี มะเร็งจาก<b>เซลล์ต่อม endocervix</b> ที่ตรวจพบ <b>HPV 18</b>",
"D":"Adenosquamous มี<b>ทั้งส่วน squamous และ glandular</b> พบเพียงส่วนน้อยของทั้งหมด และ HPV 18 พบได้บ่อย จึงไม่ใช่คู่หลักของ HPV 16 — จะถูกถ้าเป็นหญิง 45 ปี ชิ้นเนื้อเห็น<b>เซลล์สองแบบปนกันในก้อนเดียว</b>",
"E":"Small cell neuroendocrine carcinoma พบน้อยมาก ลุกลามเร็ว และสัมพันธ์กับ <b>HPV 18 เด่นกว่า 16</b> — จะถูกถ้าเป็นหญิง 38 ปี ก้อนโตเร็ว แพร่ไปตับ ชิ้นเนื้อย้อม <b>synaptophysin และ chromogranin บวก</b>"},
trap="จำแค่ว่า 16/18 เป็นคู่กันแล้วสลับชนิดเซลล์ — จับคู่ <b>16 = Squamous</b>, <b>18 = glandular และ small cell</b> · ระวังประโยค \"HPV 16 พบบ่อยสุดใน AIS\" เพราะเป็นความถี่ของเชื้อ ไม่ได้แปลว่า HPV 16 ทำให้เกิด AIS มากกว่า SCC",
summary=[
"HPV 16 → <b>SCC</b> (พบราว 55–60% ของ SCC); HPV 18 → <b>adenocarcinoma, small cell</b> เด่นขึ้น",
"HPV 16 + 18 รวมกันเป็นเหตุของมะเร็งปากมดลูกราว <b>70%</b> ทั่วโลก จึงเป็นเป้าหลักของวัคซีนทุกชนิด",
"<b>E6 → ทำลาย p53</b>; <b>E7 → ยับยั้ง RB</b> ผลคือ <b>p16 สูงขึ้น</b> จึงย้อม p16 ติดเข้มใน HSIL และมะเร็ง",
"SCC พบราว 70–80% · adenocarcinoma ราว 20–25% และ<b>สัดส่วนเพิ่มขึ้น</b>เพราะ Pap จับได้ยากกว่า",
"AIS มี <b>skip lesion</b> ได้ราว 10–15% จึงต้อง cone ขอบปลอดโรค ไม่ใช้ ablation",
"HPV เสี่ยงต่ำ <b>6, 11</b> → condyloma acuminata และ recurrent respiratory papillomatosis",
"HPV 16 ยังเป็นเหตุหลักของมะเร็ง<b>ทวารหนัก oropharynx ช่องคลอด และ vulva</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ และสไลด์ที่แปะบอกว่า HPV 18 มีสัดส่วนใน glandular มากกว่า squamous · recall จดเพียง 2 ช้อย (squamous, adenocarcinoma) อีก 3 ช้อย<b>เติมภายหลัง</b>",
mnemonic="<b>\"Sixteen = Squamous · 18 = Adeno\"</b> — Sixteen ขึ้นต้นด้วย S เหมือน Squamous",
guide="Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer; WHO position paper on HPV vaccines (2022)",
variants=[
"หญิง 41 ปี adenocarcinoma ของ cervix HPV ชนิดใดมีสัดส่วนสูงกว่าที่พบใน SCC → <b>HPV 18</b>",
"โปรตีนของ HPV ที่ทำให้ p53 ถูกทำลายผ่านระบบ ubiquitin คือ → <b>E6</b>",
"หญิง 24 ปี หูดนุ่มผิวขรุขระหลายตุ่มที่ vulva เกิดจากเชื้อใด → <b>HPV 6 และ 11</b>",
"หญิง 32 ปี cone พบ AIS ขอบบวก ยังต้องการบุตร → <b>ทำ cone ซ้ำให้ขอบปลอดโรค</b>ก่อนติดตาม"])
S('SI132|Ro401|3',K,tail="ไฟล์เฉลย A และบันทึกในไฟล์จดได้เพียงคำตอบว่า <b>\"squamous cell carcinoma\"</b>",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงไฟล์เฉลยและความสัมพันธ์ HPV 16 กับ SCC ในตำรา · rotate นี้<b>จำได้แค่คำตอบ</b> ถ้อยคำโจทย์และช้อย B–E จึงยืมจากปีอื่น อาจไม่ตรงข้อจริงทุกคำ")
S('SI129|Ro409–410|2',K,tail="ไฟล์เฉลย A ตรงกับคีย์รุ่นพี่ที่ตอบ <b>SCC</b> จากช้อยเดิม SCC, adenocarcinoma, neuroendocrine, papillary และ squamo-adenocarcinoma",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ · ช้อยที่จำได้จริงมี papillary cell carcinoma แทน glandular dysplasia (B) แต่<b>ไม่กระทบคำตอบ</b> เพราะ SCC ยังเป็นชนิดที่คู่กับ HPV 16 มากที่สุด")
S('SI128|Ro403–404|3',K,tail="ไฟล์เฉลย A ระบุว่า <b>HPV 16 พบบ่อยสุดใน SCC (~55–60%)</b> ส่วน HPV 18 เด่นใน adenocarcinoma โดยไม่มีบันทึกรุ่นพี่แนบ",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงไฟล์เฉลยและตำรา · ปีนี้<b>ไม่มีบันทึกคีย์รุ่นพี่</b>ให้เทียบ แต่ข้อเดียวกันออกซ้ำอีก 3 ปี (SI129, SI132, SI133) และตอบ SCC ตรงกันทุกครั้ง")
R(K,rec='ตัวพิมพ์: "4. which cancer is most related with HPV 16 (ข้อสอบเก่า)" · ช้อย: 1. Squamous CA · 2. Adenocarcinoma · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · กรอบแดงรอบ <b>"1. Squamous CA"</b> = คำตอบ · ตัวแดง "HPV 18" หลัง Adenocarcinoma · ลายมือเขียว: ขีดเส้นใต้ "most related with HPV 16" และ "≡ ถ้าติด HPV 16 จะเป็น CA อะไรได้มากกว่า" · สไลด์ที่แปะ: "Endocervical glandular dysplasia (EGD) / Adenocarcinoma in situ (AIS)" — "HPV 16 is the most commonly identified subtype." · "HPV 18 causes a greater proportion of glandular as compared to squamous lesions." (กรอบเขียว ลูกศรชี้ไปที่ HPV 18) · "Multifocal or skip lesions in 10-15% of cases" · ลายมือบนสไลด์: "พบน้อยกว่า CIN" · "= CGIN" · "ส่วนใหญ่ของ AIS มาจาก HPV 16" · "HPV 18 ทำให้เกิด AIS &gt; CIN" · "&gt; CIN" หลังข้อ skip lesions')

K='SI133|Ro407|18'
F(K,
interp="ตรวจภายในพบ<b>ก้อนที่ cervix แตะแล้วเลือดออก</b> ไม่บอกขนาดหรืออายุ → ถามว่าทำอะไร ช้อยมีทั้งการตัดเพื่อ<b>วินิจฉัย</b>และการตัดเพื่อ<b>รักษา</b> ต้องแยกจุดประสงค์ให้ออก",
why="การตัดชิ้นเนื้อมีสองจุดประสงค์ · <b>Diagnostic biopsy</b> เอาเนื้อน้อยที่สุดเท่าที่พอให้พยาธิแพทย์บอกชนิด ส่วน <b>LEEP/therapeutic conization</b> ตัดเซลล์ผิดปกติออกให้หมดเพื่อรักษารอยโรคก่อนมะเร็ง · ก้อนที่ contact bleeding สงสัย <b>invasive cancer</b> ซึ่งตัดเฉพาะที่ไม่หาย จึงขอแค่ <b>histopathology</b> จากก้อน จากนั้นจึง <b>staging</b> ด้วย PV, PR, คลำต่อมน้ำเหลือง และภาพถ่ายตามจำเป็น แล้วเลือก radical surgery หรือ CCRT ตามระยะ",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ล้อมกรอบ Diagnostic biopsy และจดว่า <b>\"Biopsy ที่ lesion ได้เลย\"</b>",
wrong={
"B":"LEEP ตัดทั้ง transformation zone ซึ่ง<b>เกินจำเป็น</b>เมื่อต้องการแค่ยืนยันมะเร็ง และเสี่ยงเลือดออกจากก้อน — จะถูกถ้าเป็นหญิง 32 ปี ไม่มีก้อน colposcopy เห็นรอยโรคครบ และชิ้นเนื้อเป็น <b>CIN 2–3</b>",
"C":"Cytology เป็นการคัดกรอง ผล<b>ปกติไม่ได้ตัดมะเร็งออก</b>เมื่อมีก้อนอยู่ตรงหน้า — จะถูกถ้าเป็นหญิง 27 ปี ตรวจภายใน<b>ไม่พบก้อน</b> ไม่มีเลือดออก และโรงพยาบาลยังไม่มี HPV test",
"D":"Total hysterectomy ยังไม่มีพยาธิและ stage รองรับ ถ้าเป็น IB ขึ้นไปจะเป็นการ<b>ผ่าตัดไม่พอ</b> — จะถูกถ้าเป็นหญิง 46 ปี cervix ปกติ ปวดระดูมากจาก <b>adenomyosis ที่รักษาด้วยยาแล้วไม่ดีขึ้น</b> และมีบุตรพอแล้ว",
"E":"Therapeutic conization มุ่งเอา <b>CIN ออกให้หมด</b> ไม่ใช่รักษาก้อนมะเร็งที่มองเห็น และเสี่ยงตกเลือดกับขอบบวก — จะถูกถ้าเป็นหญิง 36 ปี ชิ้นเนื้อเป็น <b>CIN 3</b> ที่ลามเข้า endocervical canal โดยไม่มีก้อน"},
trap="เห็น LEEP และ conization เป็นการตัดชิ้นเนื้อเหมือนกันจึงคิดว่าได้พยาธิด้วยอยู่แล้ว — ให้ดู<b>คำนำหน้า</b>: diagnostic = รู้ชนิด, therapeutic = เอาออกให้หมด · <b>เห็นก้อน = เอาชิ้นเล็กพอ</b>",
summary=[
"ก้อนที่ cervix + <b>contact bleeding</b> → diagnostic biopsy จากก้อนโดยตรง",
"ลำดับ: <b>biopsy → staging → รักษาตาม stage</b> ห้ามสลับ",
"Staging ทางคลินิก: <b>PV, PR, คลำ supraclavicular และ inguinal node</b> เสริมด้วย MRI, CT หรือ PET/CT",
"LEEP/conization ใช้กับ <b>CIN 2–3</b>, CIN 1 ที่ค้าง ≥2 ปี และผลเซลล์กับชิ้นเนื้อไม่สอดคล้องกัน",
"<b>Cold-knife cone</b> ให้ขอบไม่ไหม้ เหมาะกับสงสัย microinvasion หรือ AIS; LEEP ทำที่ OPD ได้",
"ผลข้างเคียงของการตัด cone: เลือดออก <b>cervical stenosis, cervical insufficiency</b> และคลอดก่อนกำหนด",
"เลือดออกหลังร่วมเพศที่ไม่มีก้อนต้องคิดถึง <b>cervicitis, ectropion, polyp</b> และตรวจ Chlamydia/GC"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ซึ่งอธิบายว่าการตัดแบบ LEEP \"เยอะเกินไปโดยไม่จำเป็น\" · โจทย์ไม่ได้บอกลักษณะก้อน ถ้าเป็น<b>ติ่งเรียบมีก้าน</b>จะใช้ polypectomy แต่ไม่มีช้อยนั้น",
mnemonic="<b>\"Diagnostic = พอรู้ชื่อโรค · Therapeutic = เอาออกหมด\"</b>",
guide="NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); FIGO staging of carcinoma of the cervix uteri (2018); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 26 ปี postcoital bleeding cervix แดงมีหนอง ไม่มีก้อน → <b>NAAT หา GC/CT และรักษา cervicitis</b>",
"Biopsy ก้อนยืนยัน SCC ขั้นต่อไปคืออะไร → <b>staging ด้วย PV, PR และภาพถ่าย</b>",
"หญิงเคยทำ cone ลึก ตั้งครรภ์ 20 สัปดาห์ cervix สั้นลงโดยไม่เจ็บ → <b>cervical insufficiency</b>",
"หลัง LEEP 7 วัน มีเลือดสดออกมาก → <b>ดูแผลและจี้หรือกดห้ามเลือด</b>"])
R(K,rec='ตัวพิมพ์: "18. ตรวจภายในเห็น cervical mass, bleed เมื่อ contact จะทำยังไง" · ช้อย: 1. LEEP · 2. Diagnostic biopsy · 3. Therapeutic Conization · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน ("cervical mass", "bleed เมื่อ contact" เป็นตัวแดง) · กรอบแดงรอบ <b>"2. Diagnostic biopsy"</b> = คำตอบ · คำอธิบาย (ไฮไลต์ส้ม): "กรณีนี้ gross lesion ชัดเจนสงสัย invasive cervical cancer แต่แรกแล้ว -&gt; Biopsy ที่ lesion ได้เลย" · "เลือก Diagnostic biopsy เพราะต้องไปดู Histopathology เพื่อ confirm ว่าเป็น cancer จริง -&gt; clinical staging (PV, PR, คลำ node, +/- Ix เท่าที่จำเป็น) -&gt; พิจารณาวิธีการรักษาตาม staging" · "LEEP กับ Therapeutic conization ทำเพื่อต้องการตัดบริเวณ cellผิดปกติออกให้หมด -&gt; ใช้กับกรณี 1. CIN2-3 2. persistent abnormal cervical cancer screening for 2 years หลังจากพบ CIN1 (เลือกได้ว่าจะ “F/U ต่อ” หรือ “treatment: ablation or conization”) -&gt; ไม่เหมาะกับกรณีสงสัย invasive cervical cancer แต่แรกแบบข้อนี้ เพราะเราต้องการแค่ยืนยันชิ้นเนื้อว่ามะเร็ง การตัดแบบนี้จะเป็นการตัดที่เยอะเกินไปโดยไม่จำเป็น"')
T(K,['Cervix','Onco'])

K='SI133|Ro407|19'
F(K,
interp="ผลคัดกรองเป็น <b>ASC-US</b> ส่องกล้องแล้วชิ้นเนื้อเป็น <b>LSIL (CIN 1)</b> → ถามแผนต่อไป ต้องใช้ทั้งผลพยาธิและ<b>ผลเซลล์ก่อนส่อง</b> เพราะเป็นตัวบอกว่ามี CIN 3 หลุดรอดหรือไม่",
why="CIN 1 เป็นผลของการติด HPV ที่<b>มักหายเองใน 1–2 ปี</b> จึงไม่ต้องรักษาทันที · แผนขึ้นกับผลก่อนส่อง: ถ้าเป็นกลุ่มเบา (<b>ASC-US, LSIL, HPV บวก</b>) ให้ติดตาม ถ้าเป็น ASC-H/HSIL ต้องสงสัยว่าส่องพลาด · แนวไทยในรูปที่รุ่นพี่แปะให้ <b>HPV หรือ co-testing ที่ 12 และ 24 เดือน</b> หรือ cytology ทุก 6 เดือน 4 ครั้ง · ผลผิดปกติเมื่อใดให้ colposcopy ซ้ำ · รักษาเมื่อ<b>ค้างนาน ≥2 ปี</b> และผู้ป่วยเลือกรักษา",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่ล้อมกรอบ <b>\"นัด Co-testing อีกที 1 ปี\"</b> และชี้หน้าแนวทางไทย",
wrong={
"A":"Cytology อย่างเดียวไวต่อ CIN 3 น้อยกว่า HPV ถ้าใช้วิธีนี้แนวไทยให้<b>ถี่กว่านั้น คือทุก 6 เดือน 4 ครั้ง</b> — จะถูกถ้าเป็นหญิง <b>23 ปี</b> ASC-US แล้วชิ้นเนื้อเป็น CIN 1 ซึ่งให้ cytology ทุก 12 เดือน 2 ครั้ง",
"B":"Diagnostic conization ใช้เมื่อผลเซลล์<b>รุนแรงกว่าชิ้นเนื้อ</b> แต่ ASC-US กับ CIN 1 สอดคล้องกันดี — จะถูกถ้าเป็นหญิง 38 ปี Pap เป็น <b>HSIL</b> แต่ชิ้นเนื้อเป็น CIN 1 และส่องเห็น SCJ ไม่ครบ",
"C":"จี้ transformation zone เป็นการรักษา<b>ก่อนถึงข้อบ่งชี้</b> เพราะ CIN 1 มักหายเอง — จะถูกถ้าเป็นหญิง 35 ปี CIN 1 <b>ค้างมาเกิน 2 ปี</b> เห็นรอยโรคครบ ไม่ลงใน canal และขอรับการรักษา",
"E":"รอบ 3 ปีใช้<b>หลังติดตามแล้วผลปกติ</b> ไม่ใช่ครั้งแรกหลังพบ CIN 1 เพราะอาจพลาด CIN 3 ที่ส่องไม่เห็น — จะถูกถ้าเป็นหญิง 34 ปี CIN 1 เมื่อ 2 ปีก่อน และ <b>co-test ปกติทั้งปีที่ 1 และ 2</b>"},
trap="ผลชื่อ <b>LSIL ในพยาธิ</b>ทำให้สลับกับ LSIL ใน cytology แล้วคิดว่าต้องส่องกล้องอีก — ที่นี่<b>ส่องไปแล้ว</b> คำว่า LSIL จึงเท่ากับ CIN 1 และขั้นต่อไปคือติดตาม · อีกจุดคือสลับ 1 ปีกับ 3 ปี",
summary=[
"CIN 1 หลัง <b>ASC-US/LSIL</b> อายุ ≥25: HPV หรือ co-test ที่ <b>12 และ 24 เดือน</b> (แนวไทยในไฟล์)",
"ASCCP 2019: <b>HPV-based test ที่ 1 ปี</b> ถ้าลบจึงยืดเป็นทุก 3 ปี ถ้าบวกหรือเซลล์ผิดปกติให้ colposcopy ซ้ำ",
"CIN 1 หลัง <b>ASC-H/HSIL</b>: ทบทวนผล ติดตามถี่ขึ้น หรือทำ <b>diagnostic excision</b>",
"อายุ &lt;25 + CIN 1: <b>cytology ทุก 12 เดือน 2 ครั้ง</b> ไม่รีบตัด เพราะหายเองได้สูงและเลี่ยงผลต่อการตั้งครรภ์",
"CIN 1 ค้าง <b>≥2 ปี</b>: ติดตามต่อหรือรักษาก็ได้ ตามความต้องการมีบุตร",
"<b>Ablation</b> ทำได้เมื่อเห็น SCJ และรอยโรคครบ ไม่สงสัยมะเร็ง และไม่มีโรคใน canal; ไม่ครบ → <b>LEEP/cone</b>",
"LSIL ในพยาธิ = <b>CIN 1</b>; HSIL ในพยาธิ = <b>CIN 2–3</b> ซึ่งต้องรักษา"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ แนวทางไทยที่แปะ และ ASCCP 2019 · ต่างกันที่หลังปีแรก: ไทยให้ตรวจ<b>ครบ 2 ปีก่อนยืดเป็น 3 ปี</b> ส่วน ASCCP ยืดได้หลัง HPV ลบครั้งแรก",
mnemonic="<b>\"CIN 1 = รอ 1 ปี · ค้าง 2 ปี ค่อยรักษา · ปกติแล้วไป 3 ปี\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines (2019); แนวทางการป้องกันและรักษามะเร็งปากมดลูก (ฉบับที่แปะในไฟล์); Williams Gynecology 4th ed. (2020) — Preinvasive lesions of the lower genital tract",
variants=[
"หญิง 30 ปี CIN 1 ครบ 1 ปี co-test พบ HPV บวก cytology ปกติ → <b>colposcopy ซ้ำ</b>",
"หญิง 40 ปี ชิ้นเนื้อเป็น CIN 3 มองเห็น SCJ ไม่ครบ → <b>LEEP หรือ cold-knife cone</b>",
"หญิงตั้งครรภ์ ชิ้นเนื้อเป็น CIN 1 → <b>ตรวจติดตามหลังคลอด ไม่รักษาขณะตั้งครรภ์</b>",
"หญิง 23 ปี ชิ้นเนื้อเป็น CIN 2 ยังไม่มีบุตร → <b>ติดตามด้วย colposcopy + cytology ทุก 6 เดือนได้</b>"])
R(K,rec='ตัวพิมพ์: "19. ASC-US, Colposcopy แล้ว Pathology เจอ LSIL จะทำยังไงต่อ" · ช้อย: 1. นัด Co-testing อีกที 3 ปี · 2. นัด Co-testing อีกที 1 ปี · 3. นัด Cytology อีกที 1 ปี · 4. Diagnostic conization · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · ลายมือเขียว: ขีดเส้นใต้ LSIL และเขียน "= CIN 1" · กรอบแดงรอบ <b>"2. นัด Co-testing อีกที 1 ปี"</b> = คำตอบ · ลูกศรแดง "ตามนี้เลย" ชี้ไปที่หน้า 43 ของ "แนวทางการป้องกันและรักษามะเร็งปากมดลูก": CIN 1 ที่ผลคัดกรองเป็น ASC-US หรือ LSIL (แผนภูมิที่ 2) ติดตามได้ 2 วิธี — (1) co-testing ที่ 1 และ 2 ปี ถ้าปกติทั้ง 2 ครั้งให้ตรวจครั้งต่อไปที่ 3 ปีหลังผลปกติครั้งที่ 2 ถ้าผิดปกติอย่างใดอย่างหนึ่งส่ง colposcopy (2) cytology ทุก 6 เดือนติดต่อกัน 4 ครั้ง ปกติทั้งหมดกลับไปคัดกรองเหมือนคนปกติ ถ้า ≥ASC-US ส่ง colposcopy · CIN 1 คงอยู่ ≥2 ปี ติดตามต่อหรือรักษาก็ได้: adequate colposcopy, TZ type 1, 2 และเห็นรอยโรคทั้งหมดใช้ ablation (cryotherapy, thermal ablation); เห็นไม่หมดใช้ conization (LEEP/LLETZ, cold-knife, laser) · CIN 1 จาก ECS ให้ทำ ECS อีกครั้งที่ 1 ปี · ตารางซ้าย (วงเขียวที่ CIN 1): hr-HPV บวก/ASC-US/LSIL — &lt;25 ปี cytology ทุก 12 เดือน 2 ครั้ง; ≥25 ปี hr-HPV หรือ co-testing ที่ 12 และ 24 เดือน หรือ cytology ทุก 6 เดือน 4 ครั้ง · ASC-H/HSIL — &lt;25 ปี colposcopy ± ECS (ปกติ: cytology และ colposcopy ทุก 6 เดือน 4 ครั้ง; ผิดปกติ: diagnostic excision); ≥25 ปี LEEP/LLETZ หรือ hr-HPV/co-testing ที่ 6, 18 และ 30 เดือน หรือ cytology (± colposcopy) ทุก 6 เดือน 4 ครั้ง')
save('A7_3')
