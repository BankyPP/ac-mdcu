import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro401|23'
F(K,
interp="หญิง 50 ปี มะเร็งปากมดลูก ก้อนที่เห็น 3.7 cm แต่ cone วัดรอยโรคได้ 4.2 cm และ <b>MRI พบ right iliac node 1.5 cm</b> ไม่ลามที่อื่น — ถาม <b>FIGO 2018 stage คู่กับการรักษา</b> โดยต่อมน้ำเหลืองเป็นตัวตัดสิน",
why="FIGO 2018 ให้ใช้ภาพถ่ายและพยาธิวิทยาร่วมกับการตรวจร่างกาย และเพิ่มกลุ่ม IIIC สำหรับโรคที่ไปต่อมน้ำเหลือง <b>โดยไม่สนขนาดก้อน</b> iliac node อยู่ในกลุ่ม pelvic จึงเป็น <b>IIIC1</b> (เติม r เมื่อรู้จากภาพ) ส่วน para-aortic เป็น IIIC2 ขนาด 3.7 หรือ 4.2 cm จึงแยกได้แค่ IB2 กับ IB3 ในคนที่ node ลบ เมื่อ node บวก การผ่าตัดอย่างเดียวไม่พอและยังต้องฉายแสงตาม จึงให้ <b>CCRT</b> คือ EBRT + cisplatin รายสัปดาห์ แล้วต่อด้วย brachytherapy",
tail="ไฟล์เฉลย IIIC1, CCRT ตรงกับรุ่นพี่ที่จด <b>\"Right iliac LN 1.5 cm = pelvic LN metastasis\"</b>",
wrong={
"A":"IB1 คือก้อน ≤2 cm ลึก &gt;5 mm และจำกัดที่ cervix ก้อนนี้ใหญ่เกินไปและมี node แล้ว — จะถูกถ้าเป็นหญิง 42 ปี <b>ก้อน 1.6 cm</b> parametrium ปกติ และ MRI ไม่พบต่อมน้ำเหลืองโต",
"B":"IB2 คือก้อน &gt;2–4 cm ตรงกับ 3.7 cm ที่ตาเห็น แต่ลืมทั้งผล cone 4.2 cm และ node — จะถูกถ้าเป็นหญิง 45 ปี <b>ก้อน 3 cm จำกัดที่ cervix</b> และ MRI ไม่พบต่อมน้ำเหลืองผิดปกติ",
"C":"IB3 (&gt;4 cm) ตรงกับผล cone 4.2 cm แต่ใช้ได้เฉพาะเมื่อ <b>node ลบ</b> และก้อนขนาดนี้แนวทางปัจจุบันก็เลือก CCRT มากกว่าผ่า — จะถูกถ้าเป็นหญิง 48 ปี ก้อน 4.5 cm <b>node ลบ</b> ในที่ที่ไม่มีเครื่องฉายแสงจึงเลือกผ่าตัด",
"E":"IIIC2 ให้ CCRT เหมือนกัน แต่ต้องพบมะเร็งที่ <b>para-aortic node</b> และต้องขยายพื้นที่ฉายแสงขึ้นไปคลุม — จะถูกถ้าเป็นหญิง 52 ปี ก้อน 5 cm และ PET/CT พบ <b>para-aortic node</b> ติดสารใต้ระดับหลอดเลือดไต"},
trap="ตัวเลข 3.7 กับ 4.2 cm ล่อให้เถียงกันว่าเป็น IB2 หรือ IB3 แล้วข้ามประโยคสุดท้าย — ให้ดู <b>ต่อมน้ำเหลืองก่อนขนาดก้อน</b> เสมอ เพราะ node บวกยกเป็น IIIC ทันที แล้วแยกต่อด้วย <b>pelvic = C1, para-aortic = C2</b>",
summary=[
"FIGO 2018 กลุ่ม IIIC: <b>IIIC1 = pelvic node, IIIC2 = para-aortic node</b> ไม่ขึ้นกับขนาดก้อนหรือการลาม parametrium",
"เติม <b>r (imaging) หรือ p (pathology)</b> เพื่อบอกหลักฐาน เช่น IIIC1r; สงสัยไม่แน่ใจให้เลือก stage ต่ำกว่า",
"Stage IB แบ่งตามขนาด: <b>IB1 ≤2 cm, IB2 &gt;2–4 cm, IB3 &gt;4 cm</b> และลึกเกิน 5 mm",
"iliac และ obturator = <b>pelvic node</b>; ขนาดสั้น &gt;8–10 mm น่าสงสัย ยืนยันได้ด้วย PET/CT หรือชิ้นเนื้อ",
"IB1, IB2 และ IIA1 ที่ node ลบ → <b>radical hysterectomy + pelvic lymphadenectomy</b> หรือฉายแสง",
"IB3, IIA2 และ IIB–IVA → <b>CCRT</b>: EBRT + cisplatin 40 mg/m² รายสัปดาห์ + brachytherapy ให้จบใน 8 สัปดาห์",
"ผ่าแล้วพบ node บวก margin บวก หรือ parametrium บวก → ต้องให้ <b>adjuvant CCRT</b>"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่วงแดงบรรทัด IIIC1 ในตาราง FIGO 2018 · ข้อจำกัดคือขนาด 1.5 cm อย่างเดียว<b>ยังไม่พิสูจน์ว่าเป็นมะเร็ง</b> ทางเวชปฏิบัติควรมี PET/CT หรือพยาธิช่วยยืนยัน",
mnemonic="<b>\"Node ชนะขนาด: Pelvic = C1 · Para-aortic = C2 → CCRT ทั้งคู่\"</b>",
guide="FIGO staging of carcinoma of the cervix uteri (2018); NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"ก้อนที่ cervix 1.5 cm แต่ผ่าแล้ว pelvic node บวก 1 ต่อม → <b>stage IIIC1p ให้ adjuvant CCRT</b>",
"ก้อน 5 cm ลาม parametrium ไม่ถึงผนังเชิงกราน node ลบ → <b>stage IIB ให้ CCRT</b>",
"หญิงมะเร็งปากมดลูก ก้อนติดผนังเชิงกราน ไตบวมน้ำข้างขวา node ลบ → <b>stage IIIB</b>",
"ตรวจพบมะเร็งทะลุเยื่อบุกระเพาะปัสสาวะจาก cystoscopic biopsy → <b>stage IVA</b>"])
S('SI132|Ro402|5',K,tail="ไฟล์เฉลย E และรุ่นพี่ตอบ <b>IIIC1, CCRT</b> ตรงกัน",
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ FIGO 2018 · ช้อย D ให้ CCRT เหมือนกันแต่ stage ผิด จึงต้องอ่าน node ให้ครบ · ข้อจำกัดคือขนาด 1.5 cm <b>ยังไม่พิสูจน์ว่าเป็นมะเร็ง</b> ควรยืนยันด้วย PET/CT หรือพยาธิ",
wrong={"D":"การรักษาถูกแล้ว แต่ IB3 ใช้กับก้อน &gt;4 cm ที่ยัง<b>จำกัดที่ cervix และ node ลบ</b> เมื่อพบ iliac node ต้องยกเป็น IIIC1 — จะถูกถ้าเป็นหญิง 50 ปี ก้อน 4.2 cm และ MRI <b>ไม่พบต่อมน้ำเหลืองโต</b>"})
R(K,
rec='ตัวพิมพ์: "23. 50 y/o woman เป็น CA cervix ตรวจร่างกายพบ gross lesion 3.7 cm on cervix ที่เหลือปกติ พบ conization พบ lesion infiltrate 4.2 cm ไม่พบการกระจายไปที่อื่น MRI พบ Right iliac LN 1.5 cm. Which stage and treatment?" · ช้อย: 1. IB1, RHND · 2. IB2, RHND · 3. IB3, RHND · 4. IIIC1, CCRT · 5. IIIC2, CCRT · ไม่มีลายมือหรือไฮไลต์',
key_='โจทย์และช้อยเหมือนไฟล์ rotate · <b>4. IIIC1, CCRT</b> (ตัวแดง = คำตอบ) · ตัวน้ำเงิน: "MRI พบ Right iliac LN 1.5 cm = pelvic LN metastasis (ปกติขนาด&lt;1.5 cm)" · สไลด์ที่แปะ "FIGO staging 2018" ภาษาอังกฤษ stage I–IVB ไฮไลต์ตามสี: IA ลึก &lt;5 mm (IA1 &lt;3 mm, IA2 ≥3–&lt;5 mm) · IB1 &lt;2 cm · IB2 ≥2–&lt;4 cm · IB3 ≥4 cm · IIA upper two-thirds of vagina · IIB parametrial involvement · IIIA lower third of vagina · IIIB pelvic wall/hydronephrosis · IIIC pelvic and/or paraaortic nodes irrespective of tumor size · IVA adjacent organs · IVB distant organs · <b>วงแดงที่ "IIIC1 Pelvic lymph node metastasis only"</b> · ลายมือสีฟ้าบนสไลด์: "ตาม size" ข้าง IB2–IB3 และ IIA1–IIA2, "bladder, rectum" ข้าง IVA, "อื่นๆ" ข้าง IVB, ที่เหลือ [อ่านไม่ออก] · เชิงอรรถ r/p notation และ QR code "FIGO cervical cancer staging 2018"')

K='SI133|Ro402|20'
F(K,
interp="หญิงวัยหมดระดู 60 กว่าปี sampling เป็น <b>endometrial carcinoma ร่วมกับก้อน adnexa กดเจ็บ</b> — ถามว่าก้อนรังไข่ชนิดใดเป็นต้นเหตุของมะเร็งเยื่อบุ ต้องหา tumor ที่<b>สร้าง estrogen</b>",
why="Granulosa cell tumor เป็น sex cord–stromal tumor ที่มี aromatase เปลี่ยน androgen เป็น <b>estradiol</b> ในวัยหมดระดูไม่มี progesterone มาถ่วง เยื่อบุจึงถูกกระตุ้นแบบ <b>unopposed estrogen</b> กลายเป็น hyperplasia ราว 25–50% และเป็น endometrial cancer (มักเป็น low-grade endometrioid) อย่างน้อยราว 5% ก้อนชนิดนี้มีเลือดออกภายในง่าย จึงปวด กดเจ็บ บิดขั้ว หรือแตกได้ ชนิด adult พบบ่อยช่วงอายุ 50 ปี และใช้ <b>inhibin B</b> เป็น marker",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่เขียนลูกศร <b>\"Granulosa cell tumor หลั่ง estrogen → Unopposed estrogen → Endometrial hyperplasia → CA endometrium\"</b>",
wrong={
"B":"Sertoli–Leydig เป็น sex cord–stromal เหมือนกันแต่ส่วนใหญ่สร้าง <b>androgen</b> พบในวัย 20–30 ปี สร้าง estrogen ได้เป็นส่วนน้อย — จะถูกถ้าเป็นหญิง 25 ปี ก้อนรังไข่ข้างเดียว <b>เสียงห้าว ขนดก clitoromegaly</b> testosterone สูง",
"C":"Serous cystadenoma เป็นถุงน้ำเยื่อบุผิวชนิดไม่ร้าย <b>ไม่สร้างฮอร์โมน</b> จึงไม่กระตุ้นเยื่อบุ — จะถูกถ้าเป็นหญิง 45 ปี ประจำเดือนปกติ ตรวจพบ<b>ถุงน้ำช่องเดียว ผนังบาง</b> ไม่มีส่วน solid ตัดออกแล้วบุด้วยเซลล์คล้ายท่อนำไข่",
"D":"Dysgerminoma เป็น germ cell tumor ของวัยรุ่น โดยทั่วไปไม่สร้าง estrogen marker คือ <b>LDH</b> — จะถูกถ้าเป็นหญิง 17 ปี ก้อน solid รังไข่โตเร็ว <b>LDH สูง</b> หรือมี gonadal dysgenesis ที่มี Y chromosome",
"E":"Mature cystic teratoma มีไขมัน ผม ฟัน <b>ไม่สร้าง estrogen</b> พบมากในวัยเจริญพันธุ์ กดเจ็บได้เมื่อบิดขั้ว — จะถูกถ้าเป็นหญิง 28 ปี ปวดท้องน้อยเฉียบพลัน ultrasound พบ<b>ก้อนมีไขมันและหินปูน</b>"},
trap="ก้อนกดเจ็บชวนให้คิดถึงแค่ torsion หรือ dermoid แล้วลืมคำถามว่าอะไร<b>ทำให้เกิดมะเร็งเยื่อบุ</b> — ให้ถามว่าก้อนไหนสร้าง estrogen และจำคู่ตรงข้าม <b>granulosa = estrogen, Sertoli–Leydig = androgen</b>",
summary=[
"ก้อนรังไข่ + endometrial hyperplasia/cancer หรือเลือดออกหลังหมดระดู → คิดถึง <b>granulosa cell tumor</b>",
"Granulosa และ thecoma สร้าง <b>estrogen</b>; Sertoli–Leydig สร้าง <b>androgen</b>; fibroma มักไม่สร้างฮอร์โมน",
"พยาธิชนิด adult: <b>Call–Exner body, coffee-bean nuclei</b> และ FOXL2 mutation พบเกือบทุกราย",
"Marker ที่ใช้ติดตาม: <b>inhibin B</b> (ไวกว่า inhibin A), AMH และ estradiol",
"ส่วนใหญ่พบตั้งแต่ <b>stage I</b> พยากรณ์ดี แต่กลับเป็นซ้ำช้าได้ถึง 5–30 ปี จึงต้องติดตามระยะยาว",
"ชนิด juvenile พบก่อนวัยสาว ทำให้เกิด <b>isosexual precocious puberty</b>",
"รักษาหลัก: ผ่าตัดกำหนดระยะ และ<b>ประเมินเยื่อบุมดลูกทุกราย</b>ที่ยังเก็บมดลูกไว้"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และข้อความ Berek ที่แปะไว้ rotate นี้จดมา 3 ช้อย (C กับ E เติมเอง) · ในชีวิตจริงต้องแยก<b>มะเร็งเยื่อบุลามไปรังไข่</b>หรือ synchronous endometrioid cancer ด้วย",
mnemonic="<b>\"Granulosa = Grow endometrium (E) · Sertoli–Leydig = Lady มีหนวด (A)\"</b>",
guide="Berek & Novak's Gynecology 17th ed. (2025) — Ovarian cancer: sex cord–stromal tumors; Williams Gynecology 4th ed. (2020) — Ovarian germ cell and sex cord–stromal tumors; NCCN Guidelines — Ovarian Cancer (ฉบับปัจจุบัน)",
variants=[
"เด็กหญิง 6 ปี เต้านมโต มีเลือดออกช่องคลอด คลำได้ก้อนรังไข่ → <b>juvenile granulosa cell tumor</b>",
"หลังผ่า granulosa cell tumor ควรติดตามด้วย marker ใด → <b>inhibin B</b>",
"พยาธิพบ Call–Exner body และนิวเคลียสคล้ายเมล็ดกาแฟ → <b>adult granulosa cell tumor</b>",
"หญิง 55 ปี ก้อนรังไข่ solid ร่วมกับ ascites และ pleural effusion ผ่าแล้วหายหมด → <b>fibroma (Meigs syndrome)</b>"])
R(K,
rec='ตัวพิมพ์: "20. Menopause อายุ 60 กว่าๆมั้ง ละ endometrial sampling เป็น endometrial carcinoma , คลำ ก้อน adnexal ได้ tenderness คิดว่าอะไรทำไรเกิด endometrial carcinoma" · ช้อย: 1. Dysgerminoma · 2. Granulosa cell tumor · 3. sertoli leydig cell · ไม่มีลายมือหรือไฮไลต์',
key_='หัวข้อมุมบน "Risk factor: Unopposed estrogen" · "MCQ" · โจทย์เดียวกัน · 1. Dysgerminoma — ตัวแดง "เกิดจาก gonadal dysgenesis ปกติไม่หลั่งฮอร์โมน" · <b>2. Granulosa cell tumor</b> (ตัวหนาสีเขียว = คำตอบ) · 3. sertoli leydig cell — ตัวแดง "หลั่ง androgen อาการที่พบจะเป็น virilization (สิว หน้ามัน ขนดก เสียงแหบ) , พบ estrogenization ได้เหมือนกัน แต่น้อยกว่า" · แผนผัง: "Granulosa cell tumor หลั่ง estrogen → Unopposed estrogen → Endometrial hyperplasia → CA endometrium" · ข้อความตำราที่แปะ (ระบุที่มา "Berek Novak\'s gynecology 6th edition") ไฮไลต์เหลือง: "About 70% of granulosa cell tumors secrete estrogen or androgens" · "Low-grade endometrial cancer occurs in association with adult granulosa cell tumors in at least 5% of cases" (และ 25% to 50% associated with endometrial hyperplasia) · "Abnormal uterine bleeding is often the initial symptom for postmenopausal women. The estrogen secretion in these patients can be sufficient to stimulate the development of endometrial cancer" · ไม่ไฮไลต์: inhibin B สูงบ่อยกว่า inhibin A, stage I 90%, may recur 5 to 30 years after initial diagnosis')

K='SI133|Ro404|8'
F(K,
interp="ถามความรู้ตรง ๆ ว่ามะเร็งรังไข่ที่<b>เกิดสัมพันธ์กับ endometriosis</b> (endometriosis-associated ovarian cancer) มี <b>histology หลักชนิดใด</b> ต้องแยกจากชนิดที่พบบ่อยที่สุดของมะเร็งรังไข่โดยรวม",
why="ใน endometrioma มีเลือดเก่าและธาตุเหล็กสะสม เกิด oxidative stress และการอักเสบเรื้อรัง เซลล์เยื่อบุสะสม mutation โดยเฉพาะ <b>ARID1A</b> และ PIK3CA จนเป็น atypical endometriosis แล้วเป็นมะเร็ง ชนิดที่สัมพันธ์แรงสุดคือ <b>clear cell carcinoma</b> (เสี่ยงราว 3 เท่า) รองลงมาคือ <b>endometrioid</b> (ราว 2 เท่า) ความเสี่ยงสัมบูรณ์ยังต่ำ คือ lifetime risk ขึ้นจากราว 1.3% เป็นไม่ถึง 2% จึงไม่ตัดรังไข่ป้องกันเป็น routine",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่ไฮไลต์ช้อยนี้ พร้อมเขียนว่า endometriosis เป็น <b>precursor โดยเฉพาะ clear cell carcinoma (OCCC)</b>",
wrong={
"A":"Dysgerminoma เป็น <b>germ cell tumor</b> มาจากเซลล์สืบพันธุ์ ไม่ได้มาจากเยื่อบุ endometriosis พบในวัยรุ่นและไวต่อเคมีบำบัด — จะถูกถ้าเป็นหญิง 18 ปี ก้อน solid ที่รังไข่ <b>LDH สูง</b> ผ่าแล้วพบเซลล์ใหญ่ใสสลับ lymphocyte",
"B":"High-grade serous เป็นมะเร็งรังไข่ที่<b>พบบ่อยที่สุดโดยรวม</b> แต่ส่วนใหญ่เริ่มจากปลายท่อนำไข่ (STIC) สัมพันธ์กับ TP53 และ BRCA — จะถูกถ้าเป็นหญิง 62 ปี ascites ก้อนสองข้าง omental cake และมี <b>BRCA1 mutation</b>",
"C":"Mucinous มักเป็นก้อนใหญ่ข้างเดียวหลายช่อง และหลายรายเป็นมะเร็งแพร่กระจายจาก<b>ทางเดินอาหาร</b> ไม่สัมพันธ์ชัดกับ endometriosis — จะถูกถ้าเป็นหญิง 48 ปี <b>ถุงน้ำหลายช่อง 25 cm</b> ข้างเดียว มีมูกเหนียว และ CEA สูง",
"E":"MMMT หรือ <b>carcinosarcoma</b> มีทั้งส่วน carcinoma และ sarcoma ดุและพบน้อย ในรังไข่เกิดร่วมกับ endometriosis ได้แต่ไม่ใช่ชนิดหลัก — จะถูกถ้าเป็นหญิง 68 ปี ก้อนเชิงกรานโตเร็ว พยาธิเห็น <b>carcinoma ปน cartilage</b>"},
trap="เห็น \"ovarian cancer\" แล้วตอบ serous เพราะพบบ่อยสุด — ให้สังเกตคำขยาย <b>\"endometriosis associate\"</b> ซึ่งเปลี่ยนคำตอบเป็น clear cell และมีแค่สองชนิดที่ต้องจำคู่กันคือ <b>clear cell กับ endometrioid</b>",
summary=[
"มะเร็งรังไข่ที่สัมพันธ์กับ endometriosis: <b>clear cell แรงที่สุด รองลงมา endometrioid</b>",
"กลไกสำคัญ: <b>ARID1A และ PIK3CA mutation</b> ผ่านระยะ atypical endometriosis",
"มะเร็งรังไข่ที่พบบ่อยสุดโดยรวมคือ <b>high-grade serous</b> จากปลายท่อนำไข่ สัมพันธ์กับ TP53 และ BRCA",
"Clear cell: พยาธิเห็น <b>hobnail cell</b> และ clear cytoplasm; เสี่ยง <b>VTE</b> และ hypercalcemia; ตอบสนอง platinum ไม่ดีในระยะลุกลาม",
"สงสัยมะเร็งใน endometrioma เมื่อพบ <b>mural nodule ที่มีเลือดเลี้ยง</b> ก้อนโตเร็ว หรืออาการเปลี่ยนหลังวัย 45 ปี",
"ความเสี่ยงสัมบูรณ์<b>ยังต่ำกว่า 2%</b> จึงไม่คัดกรองหรือตัดรังไข่ป้องกันเป็น routine",
"Endometrioid ของรังไข่พบร่วมกับ <b>endometrial cancer</b> ได้ จึงต้องประเมินเยื่อบุมดลูกด้วย"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และสไลด์ปี 3 ที่แปะว่า clear cell กับ endometrioid เป็น \"Associated with endometriosis\" ช้อยไม่มี endometrioid จึง<b>ไม่กำกวม</b> · ช้อย A เติมเองเพราะไฟล์จดมา 4 ช้อย",
mnemonic="<b>\"Endometriosis → C.E. = Clear cell, Endometrioid\"</b>",
guide="ESHRE Guideline: Endometriosis (2022) — endometriosis and cancer; Berek & Novak's Gynecology 17th ed. (2025) — Ovarian cancer; Williams Gynecology 4th ed. (2020) — Epithelial ovarian cancer",
variants=[
"หญิง 49 ปี endometrioma 9 cm มี mural nodule ที่มี flow และเกิด DVT ที่ขา → <b>สงสัย clear cell carcinoma</b>",
"รังไข่ตัดออกพบ hobnail cell และ glycogen-rich clear cytoplasm → <b>clear cell carcinoma</b>",
"หญิง BRCA1 ตัดท่อนำไข่ป้องกัน พบ STIC → เป็นรอยโรคตั้งต้นของ <b>high-grade serous carcinoma</b>",
"หญิง 30 ปี endometriosis กังวลเรื่องมะเร็ง ขอตัดรังไข่ → <b>ไม่แนะนำ ความเสี่ยงสัมบูรณ์ต่ำ</b>"])
R(K,
rec='ตัวพิมพ์: "6. Main histology of endometriosis associate ovarian cancer : serous,mucinous cystadenocarcinoma/ clear cell carcinoma/ malignant ซัมติง müllarian tumor" · ไม่มีลายมือหรือไฮไลต์',
key_='"8." (วงเขียว) "Main histology of endometriosis associate ovarian cancer :" ขีดเส้นใต้แดงที่ endometriosis และ ovarian cancer · 1. serous cystadenocarcinoma · 2. mucinous cystadenocarcinoma · <b>3. clear cell carcinoma</b> (ไฮไลต์เหลือง = คำตอบ) · 4. malignant ซัมติง müllarian tumor · ตัวแดง: "Endometriosis is an estrogen-dependent disease, which serves as a precursor of ovarian cancer, especially clear cell carcinoma (OCCC) and endometrial carcinoma." · ตารางสไลด์ "Epithelial tumors" (Tumors Cell Types and Malignant Potential / Findings): Serous — uniloculated or pauciloculated cyst, +/- papillary growth, frequently bilateral · Mucinous — multiloculated cyst, huge, &lt;10% bilateral · Endometrioid และ Clear cell (ไฮไลต์เขียว) — <b>Associated with endometriosis</b> · Transitional (Brenner) — solid mass, rare · ลายมือแดงเล็กบนตาราง [อ่านไม่ออก] · ลายมือแดงข้างตาราง: "* slide ปี 3 : SIID353"')
T(K,['Ovary','Pelvic pain & endometriosis','Onco'])

K='SI133|Ro405|1'
F(K,
interp="หญิง 30 ปี ยังไม่เป็นโรค แต่ <b>แม่เป็นมะเร็งเต้านมตอนอายุ 42 และพี่สาวเป็นทั้งมะเร็งเต้านมและรังไข่</b> — ถามการตรวจเพื่อ<b>ประเมินความเสี่ยง</b> ไม่ใช่การค้นหาก้อน",
why="ญาติสายตรงสองคนเป็นมะเร็งเต้านมตั้งแต่อายุน้อย และมีมะเร็งรังไข่ในครอบครัว เข้าได้กับ <b>hereditary breast–ovarian cancer syndrome</b> จาก BRCA1/2 (autosomal dominant ถ่ายทอด 50%) ผู้มี mutation เสี่ยงมะเร็งเต้านมตลอดชีวิตราว 60% ขึ้นไป และรังไข่ราว 40–60% ใน BRCA1 หรือ 13–30% ใน BRCA2 การตรวจ<b>ยีน</b>จึงบอกความเสี่ยงได้ ส่วน imaging บอกแค่ว่าวันนี้มีก้อนหรือไม่ ควรให้ <b>genetic counseling</b> ก่อนและหลังตรวจ และเริ่มตรวจที่พี่สาวซึ่งเป็นโรคแล้วก่อนถ้าทำได้",
tail="ไฟล์รวมเฉลย <b>BRCA gene testing</b> ส่วน rotate นี้ไม่มีไฟล์เฉลยรุ่นพี่",
wrong={
"A":"CT breast ไม่ใช่การตรวจมาตรฐานทั้งคัดกรองและประเมินความเสี่ยง ได้รังสีและ<b>ไม่บอกเรื่องพันธุกรรม</b> CT ใช้ดูการแพร่กระจาย — จะถูกถ้าเป็นหญิง 55 ปี มะเร็งเต้านมลุกลามเฉพาะที่ ต้องการ <b>CT ช่องอกและช่องท้องเพื่อกำหนดระยะ</b>",
"B":"MRI breast ไวที่สุดในการค้นหามะเร็งของกลุ่มเสี่ยงสูง แต่ใช้<b>หลังรู้แล้วว่าเสี่ยง</b> ไม่ใช่ตัวบอกความเสี่ยง — จะถูกถ้าเป็นหญิง 27 ปี <b>ตรวจพบ BRCA1 mutation แล้ว</b> มาเริ่มเฝ้าระวังประจำปี",
"D":"Mammography ค้นหามะเร็งระยะต้น แต่ในอายุ 30 เต้านมแน่นทำให้ไวลดลง และผลปกติ<b>ไม่ลดความเสี่ยงทางพันธุกรรม</b> — จะถูกถ้าเป็นหญิง 50 ปี ความเสี่ยงทั่วไป ไม่มีประวัติครอบครัว มา<b>คัดกรองตามวัย</b>",
"E":"CA 15-3 เป็น tumor marker ที่ขึ้นเมื่อโรค<b>แพร่กระจายแล้ว</b> ระยะต้นมักปกติ จึงไม่ใช้คัดกรองหรือประเมินความเสี่ยง — จะถูกถ้าเป็นหญิง 58 ปี มะเร็งเต้านมไปกระดูก กำลังรับยา ใช้<b>ติดตามการตอบสนอง</b>"},
trap="คำว่า \"breast cancer\" ชวนให้เลือก mammogram หรือ MRI — ให้อ่านคำว่า <b>\"ประเมินความเสี่ยง\"</b> แล้วถามว่าการตรวจนั้นตอบเรื่อง<b>โอกาสในอนาคต (ยีน)</b> หรือตอบว่ามีก้อนอยู่ตอนนี้ (imaging)",
summary=[
"สงสัย HBOC เมื่อญาติเป็น<b>มะเร็งเต้านมก่อน 50 ปี มะเร็งรังไข่ทุกอายุ</b> มะเร็งเต้านมสองข้าง ในเพศชาย หรือหลายคนในสายเดียวกัน",
"ขั้นตอน: <b>genetic counseling → BRCA1/2 หรือ multigene panel</b> โดยเริ่มจากญาติที่เป็นโรคก่อนถ้าทำได้",
"BRCA1 เด่นที่ <b>triple-negative</b> และรังไข่ (40–60%); BRCA2 รังไข่ 13–30% และเพิ่มมะเร็งตับอ่อน/ต่อมลูกหมาก",
"พาหะ BRCA: <b>MRI เต้านมทุกปีตั้งแต่ 25 ปี</b> และเพิ่ม mammogram ทุกปีตั้งแต่ 30 ปี",
"<b>Risk-reducing salpingo-oophorectomy</b>: BRCA1 อายุ 35–40 ปี, BRCA2 40–45 ปี เมื่อมีบุตรครบ",
"COC ลดความเสี่ยงมะเร็งรังไข่; การตัดเต้านมป้องกันลดมะเร็งเต้านมราว <b>90% ขึ้นไป</b>",
"ผลลบในครอบครัวที่ยังไม่รู้ mutation ถือว่า<b>สรุปไม่ได้</b> ต้องดูแลตามประวัติครอบครัวต่อ"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ไม่มีเฉลยรุ่นพี่ของ rotate นี้ มีแต่คีย์ไฟล์รวม ซึ่งตรง NCCN และ ACOG PB 182 · ช้อยเดิมในไฟล์รวมต่อท้ายว่า (after genetic counseling) และ<b>ควรทำเช่นนั้นจริง</b>",
mnemonic="<b>\"ถามเสี่ยง = ยีน (BRCA) · ถามมีก้อน = ภาพ (MRI/mammogram)\"</b>",
guide="ACOG Practice Bulletin No. 182: Hereditary Breast and Ovarian Cancer Syndrome (2017); NCCN Guidelines — Genetic/Familial High-Risk Assessment: Breast, Ovarian, Pancreatic, and Prostate (ฉบับปัจจุบัน); Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง 38 ปี BRCA1 mutation มีบุตรครบแล้ว ควรลดความเสี่ยงรังไข่อย่างไร → <b>risk-reducing BSO</b>",
"พี่สาวตรวจพบ BRCA2 mutation น้องสาวตรวจตำแหน่งเดียวกันไม่พบ → <b>ความเสี่ยงเท่าคนทั่วไป</b>",
"หญิง 45 ปี มะเร็งเยื่อบุมดลูก พ่อและอาเป็นมะเร็งลำไส้ใหญ่ก่อน 50 → ตรวจ <b>Lynch syndrome (MMR)</b>",
"มะเร็งรังไข่ high-grade serous ที่มี BRCA mutation ให้ยาคงสภาพกลุ่มใด → <b>PARP inhibitor</b>"])
R(K,rec='ตัวพิมพ์: "1. หญิง 30 ปี แม่เป็นมะเร็งเต้านมตอนอายุ 42 ปี พี่สาวเป็นมะเร็งเต้านม+รังไข่ ควรตรวจอะไรเพื่อนประเมินความเสี่ยงการเป็นมะเร็งเต้านม" · ช้อย: 1. BRCA · 2. MRI breast · 3. Mammography · 4. CT breast · ไม่มีลายมือหรือไฮไลต์ และไม่มีไฟล์เฉลยของ rotate นี้')

K='SI133|Ro407|17'
F(K,
interp="ถาม<b>ปัจจัยเสี่ยงของ endometrial cancer</b> จาก 5 ช้อย หลักที่ใช้คือสิ่งใดเพิ่ม <b>estrogen ที่ไม่มี progesterone ถ่วง</b> หรือเพิ่มภาวะดื้อ insulin ส่วนสิ่งที่ลดรอบ estrogen ถือว่าป้องกัน",
why="มะเร็งเยื่อบุมดลูกชนิดที่พบบ่อย (endometrioid) โตจาก <b>unopposed estrogen</b> เบาหวานชนิดที่ 2 ทำให้ insulin และ IGF-1 สูง กระตุ้นการแบ่งเซลล์เยื่อบุโดยตรง ลด SHBG ทำให้ estrogen อิสระเพิ่ม และมักมาคู่กับ<b>ความอ้วน</b>ที่ไขมันเปลี่ยน androgen เป็น estrone เบาหวานจึงเพิ่มความเสี่ยงราว 2 เท่า ส่วนยาคุมชนิดรวม การตั้งครรภ์ และ menarche ช้า ทำให้เยื่อบุได้ progesterone มากขึ้นหรือสัมผัส estrogen สั้นลง จึง<b>ลดความเสี่ยง</b>",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตีกรอบแดง <b>DM</b> และแปะตำราหัวข้อ \"โรคเบาหวานและความดันเลือดสูง\"",
wrong={
"A":"Oligomenorrhea เสี่ยงเฉพาะเมื่อเกิดจาก <b>anovulation เรื้อรัง</b> ถ้ามาจาก hypothalamic หรือ POI ซึ่ง estrogen ต่ำจะไม่เสี่ยง จึงชัดน้อยกว่า DM — จะถูกถ้าเป็นหญิง 34 ปี <b>PCOS อ้วน</b> ประจำเดือนปีละ 3 ครั้ง ถามว่าอะไรทำให้เสี่ยง",
"B":"ช่วงตั้งครรภ์มี <b>progesterone สูง</b>จากรก ยิ่งมีบุตรหลายคนยิ่งเสี่ยงน้อยลง ปัจจัยเสี่ยงคือ nulliparity — ไม่มีสถานการณ์ใดที่การตั้งครรภ์เพิ่มความเสี่ยง เพราะเป็น<b>ปัจจัยป้องกัน</b>ที่พบตรงกันหลายการศึกษา",
"C":"ยาคุมชนิดรวมมี progestin ทุกเม็ด <b>ลดความเสี่ยงราว 30–50%</b> และผลอยู่ต่อหลายปีหลังหยุด จึงไม่ใช่ unopposed estrogen — ไม่มีสถานการณ์ใดที่ COC เพิ่มความเสี่ยงนี้ เพราะยาที่เสี่ยงคือ <b>estrogen เดี่ยว</b>ในคนที่ยังมีมดลูก",
"D":"Menarche ช้าทำให้<b>จำนวนปีที่ได้ estrogen สั้นลง</b> จึงเสี่ยงน้อยลง ตัวเสี่ยงคือ early menarche กับ late menopause — ไม่มีสถานการณ์ใดที่ menarche ช้าเพิ่มความเสี่ยง เพราะทิศทางของผล<b>ตรงข้ามกัน</b>"},
trap="Oligomenorrhea ก็เสี่ยงได้ถ้ามาจาก PCOS จึงลังเล และหลายคนจำสลับ <b>early menarche กับ late menarche</b> — เลือกปัจจัยที่<b>เสี่ยงเสมอโดยไม่ต้องเติมเงื่อนไข</b> ซึ่งในรายการนี้มีแค่ DM",
summary=[
"แกนเดียวที่ต้องจำ: <b>estrogen ไม่มี progesterone ถ่วง</b> → hyperplasia → endometrioid carcinoma",
"เพิ่มความเสี่ยง: <b>อ้วน เบาหวาน ความดันสูง PCOS nulliparity</b> early menarche และ late menopause",
"จากยา/เนื้องอก: <b>estrogen เดี่ยว tamoxifen</b> (ราว 2–3 เท่า) และ granulosa cell tumor",
"พันธุกรรม: <b>Lynch syndrome</b> เสี่ยงตลอดชีวิตได้ราว 27–71% ตามตำราที่รุ่นพี่แปะ",
"ป้องกัน: <b>COC, LNG-IUS, การตั้งครรภ์</b> การออกกำลังกาย และการลดน้ำหนัก",
"อาการเตือน: <b>postmenopausal bleeding</b> → TVS ร่วมกับ endometrial sampling (ACOG 2026)",
"RTCOG GY 65-025: AUB อายุ <b>&gt;45 ปี</b> หรือเสี่ยงสูงแม้อายุน้อยกว่า ให้เก็บเยื่อบุตรวจ"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ สไลด์ metabolic syndrome และตำรา · จุดกำกวมคือช้อย A เพราะ <b>chronic anovulation</b> ก็เป็นปัจจัยเสี่ยง แต่คำว่า oligomenorrhea ลอย ๆ ไม่ได้บอกสาเหตุ DM จึงชัดกว่า",
mnemonic="<b>\"อ้วน หวาน ดัน ไม่ท้อง หมดช้า\"</b> = เสี่ยงมะเร็งเยื่อบุมดลูก",
guide="ACOG Practice Bulletin No. 149: Endometrial Cancer (2015); RTCOG GY 65-025 Approach to AUB (2565); Berek & Novak's Gynecology 17th ed. (2025) — Uterine cancer; Williams Gynecology 4th ed. (2020) — Endometrial cancer",
variants=[
"หญิง 58 ปี มะเร็งเต้านม กิน tamoxifen 4 ปี มีเลือดออกช่องคลอด → <b>endometrial sampling</b>",
"หญิง 30 ปี PCOS ขาดประจำเดือน 5 เดือน ต้องป้องกันเยื่อบุ → <b>cyclic progestin, COC หรือ LNG-IUS</b>",
"หญิงหมดระดูยังมีมดลูก ต้องการฮอร์โมนแก้ร้อนวูบวาบ → <b>estrogen ร่วมกับ progestogen</b>",
"หญิง 40 ปี มะเร็งเยื่อบุ และพ่อเป็นมะเร็งลำไส้ใหญ่ → ตรวจ <b>mismatch repair (Lynch)</b>"])
R(K,
rec='ตัวพิมพ์: "17. Risk factor ของ endometrial CA" · ช้อย: 1. Oral contraceptive pills · 2. DM · 3. Pregnancy · 4. Oligomenorrhea · 5. Late menarche · ไม่มีลายมือหรือไฮไลต์',
key_='โจทย์และช้อยเหมือนไฟล์ rotate · <b>2. DM</b> (กรอบแดง = คำตอบ) · ลายมือเขียวข้าง OCP: "→ ไม่ใช่ Unopposed E" · สไลด์ "Risk factors": 1. Unopposed estrogen 2. Endometrial hyperplasia 3. Metabolic syndromes 4. Genetic factors 5. CA Breast &amp; Treatment · ลายมือบนสไลด์: "ex. ไม่มีลูก, Obesity, Chronic Anovulation, Estrogen therapy, Estrogen producing tumor ex. Granulosa cell tumor" · "esp. คือ Complex hyperplasia w/ [อ่านไม่ออก] atypia" · "DM, HT, Dyslipidemia → Insulin resistance → [อ่านไม่ออก] Metabolism ของ Estrogen" · "(Gene: MLS1, MSH1,2, PMS2) ex. Lynch syndrome → พบ CA endometrial ตอนอายุน้อย" · "esp. BRCA1,2 mutation" · "Tamoxifen → E ER @ Endometrium" · หน้าตำราภาษาไทย "ปัจจัยเสี่ยง": 1. ภาวะเยื่อบุมดลูกงอกเกิน (estrogen ที่ไม่ได้รับ progesterone ร่วม เสี่ยงได้ถึง 9.5 เท่า) 2. สตรีที่มีบุตรยาก 3. ภาวะอ้วน (1.5 เท่าต่อ BMI ที่เพิ่ม 5) 4. ภาวะหมดระดูช้า (หลังอายุ 52 ปี 2.4 เท่า) <b>5. โรคเบาหวานและความดันเลือดสูง</b> (insulin resistance และ hyperinsulinemia) 6. มะเร็งเต้านม (2.6 เท่า, BRCA1 2.65 เท่า) 7. การได้รับยา tamoxifen (5 ปี 2–3 เท่า) 8. ประวัติโรคมะเร็งของสมาชิกในครอบครัว (Lynch syndrome ร้อยละ 27–71) 9. การได้รับฮอร์โมนทดแทน (estrogen เดี่ยว 3–15 เท่า; ฮอร์โมนรวมไม่เพิ่ม) 10. อาหาร')

K='SI133|Ro408|6'
F(K,
interp="LEEP พบมะเร็ง<b>ลุกลามพ้น basement membrane 1 mm</b> และ CT เห็น pelvic กับ para-aortic node ขนาดเพียง <b>0.3 cm</b> — ถามคำบรรยายที่ถูก ต้องตัดสินทั้งความลึกและว่าต่อมน้ำเหลืองผิดปกติหรือไม่",
why="เมื่อเซลล์ทะลุ basement membrane แล้วไม่ใช่ CIN 3 อีกต่อไป แต่ความลึก ≤3 mm ที่<b>เห็นได้เฉพาะในกล้อง</b> คือ microinvasive carcinoma FIGO 2018 <b>stage IA1</b> (&gt;3–5 mm = IA2, &gt;5 mm = IB) ต่อมน้ำเหลืองปกติก็มองเห็นใน CT ได้ เกณฑ์สงสัยคือแกนสั้น &gt;8 mm ใน pelvic และ &gt;10 mm ใน para-aortic ขนาด <b>0.3 cm จึงปกติ</b> ไม่เข้า IIIC และ IA1 ที่ไม่มี LVSI มีโอกาสไป node ต่ำกว่า 1%",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ตอบ <b>microscopy invasive</b> และจดว่าลึกไม่เกิน 3 mm \"เลยน่าจะแปลว่าเป็น stage IA1\"",
wrong={
"A":"CIN 3 หรือ carcinoma in situ คือเซลล์ผิดปกติเต็มความหนาแต่<b>ยังไม่ทะลุ basement membrane</b> เมื่อลงไป 1 mm จึงเป็นมะเร็งแล้ว — จะถูกถ้าเป็นหญิง 35 ปี LEEP พบ <b>full-thickness dysplasia</b> และ basement membrane ยังครบ",
"C":"IIIC1 ต้องมีมะเร็งใน <b>pelvic node</b> จากภาพหรือพยาธิ ต่อม 0.3 cm เป็นขนาดปกติ — จะถูกถ้าเป็นหญิง 46 ปี MRI พบ external iliac node <b>แกนสั้น 1.6 cm มี necrosis</b> และเจาะพบ squamous cell carcinoma",
"D":"IB ต้องลึก<b>เกิน 5 mm</b> และยังจำกัดที่ cervix ในที่นี้ลึกแค่ 1 mm การทะลุ stroma อย่างเดียวไม่ทำให้เป็น IB — จะถูกถ้าเป็นหญิง 41 ปี cone พบมะเร็ง<b>ลึก 8 mm กว้าง 1.5 cm</b> node ปกติ (IB1)",
"E":"IIIC2 หมายถึงมะเร็งไป <b>para-aortic node</b> ซึ่งต้องแกนสั้นเกิน 10 mm ติดสารใน PET หรือมีผลพยาธิ — จะถูกถ้าเป็นหญิง 54 ปี ก้อน 5 cm และ PET/CT พบ <b>para-aortic node 1.8 cm</b> ติดสารสูง"},
trap="CT รายงานว่า \"เจอ LN\" แล้วรีบยกเป็น IIIC ทั้งที่ต่อมปกติก็เห็นได้ — ให้ดู<b>ขนาดแกนสั้น</b>ทุกครั้ง (0.3 cm = 3 mm) แล้วค่อยใช้ <b>ความลึกจาก cone</b> กำหนด stage",
summary=[
"ไม่ทะลุ basement membrane = <b>CIN 3/CIS</b>; ทะลุแล้วลึก ≤3 mm = <b>IA1</b>; &gt;3–5 mm = <b>IA2</b>; &gt;5 mm = IB",
"FIGO 2018 <b>ไม่ใช้ความกว้าง 7 mm</b> ในการแบ่ง stage IA แล้ว และ LVSI ไม่เปลี่ยน stage แต่ต้องรายงาน",
"วินิจฉัย IA ต้องใช้ <b>cone/LEEP ที่เห็น margin</b> ไม่ใช่ punch biopsy",
"Node น่าสงสัยเมื่อแกนสั้น <b>pelvic &gt;8 mm, para-aortic &gt;10 mm</b> กลมผิดรูป หรือมี necrosis",
"IA1 ไม่มี LVSI: ต้องการบุตร → <b>conization margin ลบ</b>; มีบุตรพอ → simple hysterectomy ไม่ต้องเลาะ node",
"IA1 ที่มี LVSI หรือ IA2 → เพิ่ม<b>การประเมิน pelvic node</b> (sentinel หรือ lymphadenectomy)",
"LEEP margin บวก → <b>ทำ cone ซ้ำ</b>เพื่อหาความลึกที่แท้จริงก่อนวางแผนรักษา"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ FIGO 2018 · รุ่นพี่เขียนว่า <b>\"เดาว่า 0.3 cm หมายถึงว่ายังไม่มี lymph node metas\"</b> ซึ่งถูกตามเกณฑ์ขนาด ส่วนช้อย A กับเลข stage เว็บเติมเพื่อให้โจทย์ชัด",
mnemonic="<b>\"IA = 3 กับ 5: ≤3 mm = A1 · ≤5 mm = A2 · เกิน 5 = B\"</b>",
guide="FIGO staging of carcinoma of the cervix uteri (2018); NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 29 ปี ต้องการบุตร cone พบลึก 2 mm ไม่มี LVSI margin ลบ → <b>ติดตาม ไม่ต้องผ่าเพิ่ม</b>",
"cone พบมะเร็งลึก 4 mm margin ลบ → <b>stage IA2 ต้องประเมิน pelvic node</b>",
"LEEP พบ CIN 3 แต่ margin ด้านในบวกและมี microinvasion → <b>cold knife conization ซ้ำ</b>",
"หญิง 45 ปี IA1 ไม่มี LVSI มีบุตรครบแล้ว → <b>simple (extrafascial) hysterectomy</b>"])
R(K,
rec='ตัวพิมพ์: "6. cervix CA ทำ leep มาเจอ invasive ไป basement membrane 1 mm CT เจอ LN pelvic, paraaortic 0.3 cm ขอ description ที่ถูกต้องของ CA นี้" · ช้อย: 1. microscopy invasive · 2. stromal invasive · 3. pelvic involvement · 4. paraaortic involvement · ไม่มีลายมือหรือไฮไลต์',
key_='โจทย์และช้อยเหมือนไฟล์ rotate · <b>1. microscopy invasive</b> (ตัวแดง = คำตอบ) · ตารางที่แปะ "Normal Size of Lymph Nodes" (Normal Short-Axis Diameter): Pelvic lymph nodes (obturator, internal/external iliac) ≤ 8 mm, above 8 mm is suspicious · Paraaortic lymph nodes ≤ 10 mm, above 10 mm is suspicious · Inguinal nodes ≤ 15 mm, can be slightly larger due to reactive causes · ข้อความ: "เดาว่า 0.3 cm หมายถึงว่ายังไม่มี lymphnode metas ถ้าแบบนั้น + basement membrane 1mm (ไม่เกิน stromal invasion 3 mm in depth) เลยน่าจะแปลว่าเป็น stage IA1 หรือ microscopic" · สไลด์ศิริราช "FIGO Staging 2018" TABLE 1 FIGO staging of cancer of the cervix uteri (2018) stage I–IVB พร้อม QR code')
save('A10_1')
