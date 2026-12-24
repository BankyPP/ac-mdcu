import sys; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l99_08_common import mk, save
Q={}
G_GRN="Greenberg MS. Handbook of Neurosurgery, 10th ed. Thieme 2023"
G_EANOG="Weller M, et al. EANO guidelines on the diagnosis and treatment of diffuse gliomas of adulthood. Nat Rev Clin Oncol 2021;18:170–186"
G_ST="Stupp R, et al. Radiotherapy plus concomitant and adjuvant temozolomide for glioblastoma. N Engl J Med 2005;352:987–996"
G_ST5="Stupp R, et al. Effects of radiotherapy with concomitant and adjuvant temozolomide versus radiotherapy alone on survival in glioblastoma: 5-year analysis of the EORTC-NCIC trial. Lancet Oncol 2009;10:459–466"
G_HEG="Hegi ME, et al. MGMT gene silencing and benefit from temozolomide in glioblastoma. N Engl J Med 2005;352:997–1003"
G_WHO="Louis DN, et al. The 2021 WHO Classification of Tumors of the Central Nervous System: a summary. Neuro Oncol 2021;23:1231–1251"
G_MET="Vogelbaum MA, et al. Treatment for brain metastases: ASCO-SNO-ASTRO guideline. J Clin Oncol 2022;40:492–516"
G_VS="Goldbrunner R, et al. EANO guideline on the diagnosis and treatment of vestibular schwannoma. Neuro Oncol 2020;22:31–45"
G_WAL="Walker MD, et al. Evaluation of BCNU and/or radiotherapy in the treatment of anaplastic gliomas (BTSG 69-01). J Neurosurg 1978;49:333–343"

mk(Q,71,[9],
stem="A 68-year-old woman with a 2.5-cm vestibular schwannoma has severe heart failure and is unfit for general anesthesia. Her neurosurgeon offers stereotactic radiosurgery. In this role, radiosurgery serves mainly as an alternative to which treatment?",
opts=["Open microsurgical resection","Lifelong dexamethasone therapy","Systemic chemotherapy with temozolomide","Ventriculoperitoneal shunting of cerebrospinal fluid","Whole-brain radiotherapy in thirty fractions"],
interp="Vestibular schwannoma 2.5 cm ผู้ป่วยดมยาไม่ได้ ได้ SRS → ถามว่า SRS <b>ใช้แทนอะไร</b> → ลายมือหน้า 9 <b>Stereotactic radiosurgery … ใช้แทนผ่าตัด</b>",
why="ชื่อ <b>radio-surgery</b> บอกบทบาทอยู่แล้ว คือ<b>ทำหน้าที่แทนมีดผ่าตัด</b> · ใช้ระบบพิกัด XYZ (frame/mask + MRI) ยิงลำรังสีจำนวนมาก<b>จากหลายทิศรวมที่ก้อน</b> แต่ละลำ dose ต่ำ ผ่านเนื้อดีได้ แต่จุดที่รวมกันได้ dose สูงพอทำลายก้อนใน<b>ครั้งเดียว</b> ไม่ต้องดมยาสลบหรือเปิดกะโหลก · จึงเหมาะกับก้อนเล็กขอบชัด (≤ 3 cm สำหรับ VS) ในผู้ป่วยที่<b>ผ่าตัดเสี่ยง</b> เช่น สูงอายุหรือโรคหัวใจ · EANO 2020 ให้ SRS เป็นทางเลือกหลักของ vestibular schwannoma ขนาดเล็ก-กลาง ควบคุมก้อนได้ราว 90% ขึ้นไป แต่ก้อนไม่หายไป เพียงหยุดโต · สไลด์หน้า 9 ลายมือ Stereotactic Radiosurgery <b>\"= กำหนดพิกัด XYZ → RT จากหลายจุด : focus อยู่ที่ lesion\"</b> <b>\"ใช้แทนผ่าตัด\"</b>",
wrong={"B":"Dexamethasone ลด vasogenic edema รอบก้อนชั่วคราว ไม่ได้ควบคุมก้อน และใช้ระยะยาวมีผลข้างเคียงมาก · จะถูกถ้าเป็นผู้ป่วย metastasis ที่มี edema รอบก้อนมากจนแขนอ่อนแรง ระหว่างรอผ่าตัดหรือฉายแสง",
"C":"Temozolomide เป็นยาเคมีของ glioma ไม่มีบทบาทใน vestibular schwannoma ซึ่งเป็นก้อน benign ที่โตช้า · จะถูกถ้าเป็นผู้ป่วย GBM หลังผ่าตัดที่ได้ RT 60 Gy ร่วมกับ temozolomide ตาม Stupp protocol",
"D":"VP shunt แก้ hydrocephalus ไม่ได้ควบคุมก้อน ใช้เมื่อก้อน CPA ใหญ่กด fourth ventricle · จะถูกถ้าเป็นผู้ป่วย vestibular schwannoma ขนาด 5 cm กด fourth ventricle จนโพรงสมองขยายและมีอาการ ICP สูง",
"E":"WBRT ฉายทั้งสมองใช้กับ metastasis จำนวนมาก ไม่ใช้กับก้อน benign ก้อนเดียว และทำให้ความจำเสื่อม · จะถูกถ้าเป็นผู้ป่วยมะเร็งปอดที่มีก้อนในสมองมากกว่า 10 ก้อน ร่วมกับ hippocampal avoidance"},
trap="คำว่า <b>radio</b> ชวนเทียบกับการฉายแสงแบบอื่น (WBRT) · แต่ลายมือชี้ว่า SRS <b>ใช้แทนผ่าตัด</b> — ทำลายก้อนเฉพาะจุดครั้งเดียวเหมือนมีด",
summary=["SRS = พิกัด XYZ → RT จากหลายจุด focus ที่ lesion · ใช้แทนผ่าตัด · ครั้งเดียวจบ (ลายมือหน้า 9)","SRT = large tumor → RT หลายครั้ง","ข้อบ่งชี้: ก้อนเล็กขอบชัด · ผ่าตัดเสี่ยง · ก้อนลึก/ใกล้โครงสร้างสำคัญ","VS ≤ 3 cm: SRS ควบคุมได้ ≥ 90% (EANO 2020) · ก้อนไม่หาย แค่หยุดโต","Metastasis 1–4 ก้อน → SRS (ASCO-SNO-ASTRO 2022)","เครื่องมือ: Gamma Knife · LINAC · CyberKnife"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 9 ลายมือเขียน SRS ใช้แทนผ่าตัดตรงตัว · EANO 2020 ให้ SRS เป็นทางเลือกแทนการผ่าตัดใน vestibular schwannoma ขนาดเล็ก-กลาง โดยเฉพาะผู้ป่วยที่ผ่าตัดเสี่ยง",
mnemonic="<b>‘Radio-Surgery = มีดที่ทำจากรังสี’</b>",
guide=G_VS+"; "+G_MET,
variants=["Metastasis 2 ก้อน 1.5 cm ไม่มีอาการ → SRS แทนการผ่าตัด","Meningioma 2 cm ที่ cavernous sinus → SRS เพราะผ่าตัดเสี่ยงเส้นประสาท","Vestibular schwannoma 4 cm กด brainstem → ผ่าตัด ไม่ใช่ SRS","AVM เล็กที่ลึกใน basal ganglia → SRS หลอดเลือดค่อย ๆ ปิดภายใน 2–3 ปี"])

mk(Q,72,[9],
stem="Which chemotherapy is standard alongside radiotherapy after resection of a glioblastoma?",
opts=["Cisplatin with etoposide","High-dose methotrexate","Doxorubicin","Imatinib","Temozolomide"],
interp="ถามยาเคมีมาตรฐานที่ให้คู่กับ RT หลังผ่าตัด GBM → ลายมือหน้า 9 <b>alkylating group ผ่าน BBB ได้ดี e.g. temozolomide → tx glioblastoma multiforme</b>",
why="<b>Temozolomide (TMZ)</b> เป็นยากลุ่ม <b>alkylating agent</b> ชนิดรับประทาน เติมหมู่ methyl ที่ตำแหน่ง O6 ของ guanine ทำให้ DNA ของเซลล์ก้อนเสียหาย · เป็นโมเลกุลเล็กละลายไขมันได้ จึง<b>ผ่าน blood–brain barrier</b> ได้ดี · <b>Stupp protocol</b> = หลัง maximal safe resection ให้ <b>RT 60 Gy ใน 30 ครั้ง ร่วมกับ TMZ 75 mg/m² ทุกวัน</b> แล้วให้ <b>TMZ ต่อ 150–200 mg/m² วันที่ 1–5 ทุก 28 วัน 6 รอบ</b> · เพิ่ม median survival จาก 12.1 เป็น <b>14.6 เดือน</b> และ 2-yr survival 10% → 27% · ได้ผลมากเมื่อ <b>MGMT promoter methylated</b> · EANO 2021 ยังใช้ Stupp เป็นมาตรฐาน (± TTFields) · สไลด์หน้า 9 ลายมือ <b>\"พวก alkylating group จะผ่าน BBB ได้ดี\"</b> <b>\"e.g. temozolomide → tx glioblastoma multiforme, anaplastic astrocytoma\"</b>",
wrong={"A":"Cisplatin + etoposide เป็นสูตรของ germ cell tumor (รวม NGGCT ในสมอง) และ small cell lung cancer ไม่ใช่ glioma · จะถูกถ้าเป็นวัยรุ่นที่มีก้อน pineal ร่วมกับ AFP และ β-hCG สูงใน CSF (nongerminomatous germ cell tumor)",
"B":"High-dose methotrexate เป็นยาหลักของ primary CNS lymphoma ผ่าน BBB ได้เมื่อให้ขนาดสูง ไม่ใช่ยาของ GBM · จะถูกถ้าเป็นผู้ป่วยก้อน enhance สม่ำเสมอรอบ ventricle ที่ biopsy ยืนยันว่าเป็น diffuse large B-cell lymphoma",
"C":"Doxorubicin ผ่าน BBB ได้น้อยมาก ใช้กับ sarcoma, มะเร็งเต้านม และ lymphoma นอกสมอง · จะถูกถ้าเป็นผู้ป่วย soft tissue sarcoma ที่ต้นขาซึ่งกระจายไปปอด และต้องการเคมีบำบัดแบบ systemic",
"D":"Imatinib เป็น tyrosine kinase inhibitor ต่อ BCR-ABL และ KIT ใช้กับ CML และ GIST ไม่มีบทบาทใน GBM · จะถูกถ้าเป็นผู้ป่วย GIST ที่กระเพาะอาหารขนาด 8 cm หลังผ่าตัดที่มีความเสี่ยงกลับเป็นซ้ำสูง"},
trap="High-dose methotrexate (ช้อย B) ก็ ‘ยาเคมีที่ใช้กับก้อนในสมอง’ แต่เป็นของ <b>lymphoma</b> · GBM = <b>temozolomide</b> (alkylating ผ่าน BBB)",
summary=["Chemotherapy: alkylating group ผ่าน BBB ได้ดี e.g. temozolomide → GBM, anaplastic astrocytoma (ลายมือหน้า 9)","Stupp: RT 60 Gy/30 fx + TMZ 75 mg/m² ทุกวัน → TMZ 150–200 mg/m² D1–5 q28d × 6","Median survival 12.1 → 14.6 เดือน · 2-yr 10% → 27%","MGMT promoter methylated → ได้ประโยชน์จาก TMZ มาก","ผลข้างเคียง TMZ: เกล็ดเลือดต่ำ · lymphopenia → ป้องกัน PCP","ยาอื่นตามก้อน: PCNSL = HD-MTX · germ cell = platinum-based"],
opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ลายมือยก temozolomide สำหรับ GBM และ anaplastic astrocytoma ตรงตัว · Stupp 2005 และ EANO 2021 ใช้ TMZ ร่วม RT เป็นมาตรฐาน",
mnemonic="<b>‘TMZ = Travels through the BBB to Murder glioma’</b>",
guide=G_ST+"; "+G_EANOG,
variants=["GBM MGMT methylated อายุ 50 ปี → Stupp protocol ได้ประโยชน์มาก","GBM ผู้สูงอายุ 75 ปี MGMT methylated สภาพไม่ดี → TMZ อย่างเดียวหรือ RT ระยะสั้น + TMZ","ผู้ป่วยกิน TMZ เกล็ดเลือดต่ำ → หยุดยาชั่วคราว ลดขนาด","PCNSL → high-dose methotrexate ไม่ใช่ TMZ"])

mk(Q,73,[9],
stem="A 52-year-old man has a newly resected glioblastoma. His oncologist orders a tissue test to estimate how much benefit he will gain from temozolomide. Which molecular marker predicts this?",
opts=["IDH1 R132H mutation","Codeletion of 1p and 19q","EGFR amplification","MGMT promoter methylation","Ki-67 proliferation index above thirty percent"],
interp="GBM หลังผ่าตัด แพทย์สั่งตรวจชิ้นเนื้อเพื่อ<b>ทำนายประโยชน์จาก temozolomide</b> → ถาม marker → <b>MGMT promoter methylation</b> (ยาที่ลายมือหน้า 9 ยกเป็นตัวอย่าง)",
why="Temozolomide ฆ่าเซลล์โดยเติมหมู่ methyl ที่ <b>O6-guanine</b> ของ DNA · เอนไซม์ <b>MGMT (O6-methylguanine-DNA methyltransferase)</b> ซ่อมรอยนี้ได้ ทำให้เซลล์ดื้อยา · ถ้า <b>promoter ของยีน MGMT ถูก methylate</b> ยีนจะเงียบ สร้างเอนไซม์ไม่ได้ เซลล์จึง<b>ไวต่อ TMZ</b> · Hegi 2005: กลุ่ม methylated ที่ได้ RT + TMZ มี median survival ราว <b>21.7 เดือน</b> เทียบ unmethylated ราว 12.7 เดือน · พบ methylation ราว 35–45% ของ GBM · EANO 2021 ใช้ MGMT ช่วยเลือกการรักษา โดยเฉพาะผู้สูงอายุ (methylated → TMZ ได้ประโยชน์ · unmethylated → พิจารณา RT อย่างเดียว) · เป็น <b>predictive marker</b> ส่วน IDH และ 1p/19q ใช้จำแนกชนิดก้อน · สไลด์หน้า 9 ลายมือ <b>\"พวก alkylating group จะผ่าน BBB ได้ดี\"</b> <b>\"e.g. temozolomide → tx glioblastoma multiforme, anaplastic astrocytoma\"</b>",
wrong={"A":"IDH mutation ใช้จำแนกชนิดก้อนตาม WHO 2021: ถ้ามี IDH mutation จะเป็น astrocytoma IDH-mutant ไม่ใช่ GBM และพยากรณ์ดีกว่า · จะถูกถ้าเป็นการแยกว่าก้อน grade 4 ในผู้ป่วยอายุ 35 ปีที่เคยเป็น low-grade glioma คือ astrocytoma IDH-mutant",
"B":"1p/19q codeletion ร่วมกับ IDH mutation คือเกณฑ์วินิจฉัย oligodendroglioma และทำนายการตอบสนองต่อ PCV · จะถูกถ้าเป็นผู้ป่วยก้อน frontal มี calcification ชักเป็นอาการแรก ที่ต้องยืนยันว่าเป็น oligodendroglioma",
"C":"EGFR amplification เป็นหนึ่งในเกณฑ์ molecular ที่ทำให้วินิจฉัย GBM ได้แม้ภาพทางพยาธิดูเกรดต่ำ ไม่ได้ทำนายผลของ TMZ · จะถูกถ้าเป็นผู้ป่วย IDH-wildtype diffuse astrocytoma ที่ต้องการเกณฑ์ molecular เพื่อยกเป็น glioblastoma",
"E":"Ki-67 บอกอัตราการแบ่งตัวของเซลล์ ช่วยบอกความรุนแรงทั่วไป แต่ไม่ได้ทำนายการตอบสนองต่อยาตัวใดตัวหนึ่ง · จะถูกถ้าเป็นการประเมินว่า meningioma หรือ pituitary adenoma มีแนวโน้มโตเร็วและกลับเป็นซ้ำ"},
trap="IDH (ช้อย A) เป็น marker ที่ดังที่สุดของ glioma จึงชวนเลือก · แต่ IDH = <b>จำแนกชนิด/พยากรณ์</b> · ตัวที่<b>ทำนายผล TMZ</b> = <b>MGMT methylation</b>",
summary=["Temozolomide = alkylating ผ่าน BBB → GBM, anaplastic astrocytoma (ลายมือหน้า 9)","TMZ methylate O6-guanine · MGMT ซ่อม → ดื้อยา","MGMT promoter methylated → ยีนเงียบ → ไวต่อ TMZ (พบ 35–45%)","Hegi 2005: methylated + RT/TMZ median ~21.7 เดือน vs unmethylated ~12.7","ผู้สูงอายุ: methylated → TMZ · unmethylated → RT อย่างเดียว (EANO 2021)","IDH · 1p/19q = จำแนกชนิด · EGFR/TERT/+7−10 = เกณฑ์ GBM"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 9 ลายมือให้ temozolomide สำหรับ GBM ส่วน MGMT ไม่ได้อยู่ในสไลด์ แต่ Hegi 2005 และ EANO 2021 ยืนยันว่าเป็น predictive marker ของ TMZ ที่ใช้จริงในเวชปฏิบัติ",
mnemonic="<b>‘MGMT ปิดเสียง (methylated) = TMZ ได้ผล’</b>",
guide=G_HEG+"; "+G_EANOG,
variants=["GBM อายุ 72 ปี MGMT unmethylated สภาพปานกลาง → RT ระยะสั้นอย่างเดียว","ก้อน frontal มี IDH mutation + 1p/19q codeletion → oligodendroglioma","ก้อนเกรดต่ำ IDH-wildtype มี TERT promoter mutation → glioblastoma","Astrocytoma IDH-mutant grade 4 ในผู้ป่วยอายุ 35 ปี → พยากรณ์ดีกว่า GBM"])

mk(Q,74,[9],
stem="When choosing a chemotherapeutic agent for a primary malignant brain tumor, which drug property matters most for it to reach tumor cells?",
opts=["High water solubility with a large molecular size","Strong binding to plasma albumin","Exclusive renal excretion without liver metabolism","Ability to cross the blood–brain barrier","Selective activity only against hematologic cells"],
interp="ถามคุณสมบัติของยาเคมีที่สำคัญที่สุดสำหรับก้อนในสมอง → ลายมือหน้า 9 <b>พวก alkylating group จะผ่าน BBB ได้ดี</b>",
why="<b>Blood–brain barrier (BBB)</b> เกิดจาก <b>tight junction ของ endothelium</b> หลอดเลือดฝอยสมอง ร่วมกับ astrocyte foot process และปั๊ม <b>P-glycoprotein</b> ที่ขับยาออก · ยาส่วนใหญ่ที่<b>โมเลกุลใหญ่ ละลายน้ำ จับโปรตีนในเลือดมาก</b> ผ่านไม่ได้ · แม้ก้อนส่วนที่ enhance มี BBB รั่ว แต่<b>เซลล์ที่แทรกอยู่ขอบก้อนอยู่หลัง BBB ปกติ</b> ยาที่ผ่านไม่ได้จึงไม่ถึงเซลล์ที่ทำให้กลับเป็นซ้ำ · ยาที่ใช้ได้จึงต้อง<b>โมเลกุลเล็ก ละลายในไขมัน</b> เช่น alkylating agent: <b>temozolomide</b>, nitrosourea (carmustine/BCNU, lomustine/CCNU) และ procarbazine (สูตร PCV) · ส่วน methotrexate ต้องให้ขนาดสูงจึงผ่านได้ · สไลด์หน้า 9 ลายมือ <b>\"พวก alkylating group จะผ่าน BBB ได้ดี\"</b>",
wrong={"A":"ยาที่ละลายน้ำดีและโมเลกุลใหญ่ผ่าน BBB ได้น้อยที่สุด ตรงข้ามกับคุณสมบัติที่ต้องการ เช่น antibody ขนาดใหญ่ · ไม่มีสถานการณ์ใดที่โมเลกุลใหญ่ละลายน้ำผ่าน BBB ปกติได้ดี เพราะ tight junction กั้นไว้",
"B":"ยาที่จับ albumin มากเหลือยาอิสระน้อย ผ่าน BBB ได้น้อยลง · จะถูกถ้าเป็นการประเมินยาที่จับ albumin มาก เช่น phenytoin ในผู้ป่วย albumin ต่ำ ซึ่งต้องคำนวณระดับยาอิสระใหม่",
"C":"ทางขับยาออกทางไตหรือตับมีผลต่อการปรับขนาดยา แต่ไม่ได้ตัดสินว่ายาเข้าถึงก้อนในสมองหรือไม่ · จะถูกถ้าเป็นการเลือกขนาดยาในผู้ป่วยไตวาย ที่ต้องเลี่ยงหรือลดยาที่ขับทางไต เช่น methotrexate ขนาดสูง",
"E":"ยาที่ออกฤทธิ์เฉพาะเซลล์เม็ดเลือดใช้กับ leukemia/lymphoma ไม่ได้ช่วย glioma ซึ่งเป็นเซลล์ glia · จะถูกถ้าเป็นการเลือกยาสำหรับ chronic myeloid leukemia ที่มี BCR-ABL ซึ่งใช้ tyrosine kinase inhibitor"},
trap="ช้อย B, C ฟังเป็นเภสัชวิทยาที่ดูเป็นวิชาการ · คำถามคือยา ‘<b>เข้าถึงเซลล์ก้อนในสมอง</b>’ → ตัวกำหนดคือ <b>ผ่าน BBB</b> ตามลายมือ",
summary=["Chemotherapy: alkylating group ผ่าน BBB ได้ดี e.g. temozolomide (ลายมือหน้า 9)","BBB: tight junction ของ endothelium · astrocyte foot process · P-glycoprotein","ผ่านได้: โมเลกุลเล็ก ละลายในไขมัน จับโปรตีนน้อย","ขอบก้อนที่แทรกอยู่หลัง BBB ปกติ → ยาต้องผ่าน BBB จริง","ยาที่ใช้: temozolomide · lomustine/carmustine · procarbazine (PCV) · HD-MTX ใน PCNSL","Carmustine wafer (Gliadel) วางในโพรงผ่าตัด เลี่ยง BBB"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 9 ลายมือเน้นตรงตัวว่ายากลุ่ม alkylating ใช้ได้เพราะผ่าน BBB ได้ดี (ไฮไลต์ไว้) · ตรงกับหลักเภสัชวิทยาของยา neuro-oncology ใน Greenberg",
mnemonic="<b>‘ยาสมองต้องเล็ก มัน ลอด BBB’</b>",
guide=G_GRN+"; "+G_EANOG,
variants=["GBM หลังผ่าตัด → temozolomide เพราะผ่าน BBB","Oligodendroglioma 1p/19q codeleted → RT + PCV (procarbazine, CCNU, vincristine)","PCNSL → methotrexate ขนาดสูงเพื่อให้ผ่าน BBB","ผ่าตัด GBM แล้ววาง carmustine wafer ในโพรงผ่าตัด → ส่งยาโดยไม่ต้องผ่าน BBB"])

mk(Q,75,[9],
stem="A 78-year-old man with a large glioblastoma declines surgery, radiotherapy and chemotherapy. His daughter has read that modern treatment gives patients more than a year. With supportive care alone, what is his expected median survival?",
opts=["About 2 weeks","About 2 months","About 14.6 months","About 2 years","About 5 years"],
interp="GBM <b>ไม่รับการรักษาใดเลย</b> (supportive care) ลูกสาวอ่านว่ารักษาแล้วอยู่ได้เกินปี → ถาม median survival → ลายมือหน้า 9 <b>no Sx = อยู่ได้ 2 mo</b>",
why="GBM (WHO 2021: IDH-wildtype grade 4) เป็นก้อน<b>ร้ายที่สุดและโตเร็วที่สุด</b>ใน glioma ก้อนเพิ่มขนาดเร็วร่วมกับ vasogenic edema ทำให้ ICP สูงและเกิด herniation · เมื่อไม่ได้รับการรักษาเลย (อาจมีเพียง dexamethasone) median survival สั้นมาก ลายมือให้ <b>ราว 2 เดือน</b> (ข้อมูลประชากรสมัยใหม่รายงานราว 3–4 เดือน) · แต่ละขั้นของการรักษาเพิ่มชีวิตตามลายมือ: <b>ผ่าตัด 6 เดือน → ผ่าตัด + RT 9 เดือน → เพิ่ม chemo 11 เดือน</b> · ปัจจุบัน Stupp protocol ให้ <b>14.6 เดือน</b> ซึ่งเป็นตัวเลขที่ลูกสาวได้ยิน แต่ใช้กับผู้ที่ได้รับการรักษาครบเท่านั้น · สไลด์หน้า 9 ตารางลายมือ <b>\"no Sx = อยู่ได้ 2 mo · Sx = 6 mo · Sx + RT = 9 mo · chemo = 11 mo\"</b>",
wrong={"A":"2 สัปดาห์สั้นเกินไปสำหรับ GBM ส่วนใหญ่ ยกเว้นมาด้วย herniation หรือเลือดออกในก้อนรุนแรง · จะถูกถ้าเป็นผู้ป่วย GBM ที่มาด้วยรูม่านตาขยายข้างเดียว ซึมลงจาก uncal herniation และญาติไม่ต้องการผ่าตัด",
"C":"14.6 เดือนคือ median survival จาก Stupp protocol (ผ่าตัด + RT + temozolomide) ซึ่งเป็นตัวเลขที่ลูกสาวอ่านมา ไม่ใช่ของผู้ที่ไม่รับการรักษา · จะถูกถ้าเป็นผู้ป่วย GBM อายุ 55 ปีที่ได้ผ่าตัดแล้ว RT 60 Gy ร่วมกับ temozolomide ครบ",
"D":"2 ปีเป็นเวลาที่ผู้ป่วย GBM ที่ได้ Stupp protocol รอดเพียงราว 27% หรือผู้ป่วย MGMT methylated บางส่วน · จะถูกถ้าเป็นผู้ป่วยอายุน้อย ผ่าตัดเอาออกหมด MGMT methylated และได้รับ Stupp ร่วมกับ TTFields",
"E":"5 ปีเป็น median survival ของ glioma เกรดต่ำกว่า ไม่ใช่ GBM ที่ไม่ได้รักษา (GBM รอด 5 ปีไม่ถึง 10% แม้ได้ Stupp) · จะถูกถ้าเป็นผู้ป่วย astrocytoma IDH-mutant grade 2 ที่ได้รับการผ่าตัดและ RT ร่วมกับ chemo"},
trap="ข้อความ ‘รักษาแล้วอยู่ได้เกินปี’ ล่อให้เลือก <b>14.6 เดือน</b> (Stupp) · คำถามคือ<b>ไม่รักษาเลย</b> = <b>ราว 2 เดือน</b> ตามลายมือ",
summary=["GBM survival (ลายมือหน้า 9): no Sx 2 เดือน · Sx 6 · Sx + RT 9 · chemo 11 (บางคน 6–10 ปี)","Stupp 2005: RT + TMZ → 14.6 เดือน · RT อย่างเดียว 12.1 เดือน","2-yr survival 27% vs 10% · 5-yr 9.8% vs 1.9%","ข้อมูลประชากรสมัยใหม่: ไม่รักษา median ราว 3–4 เดือน · ICP สูงจากก้อน + edema → herniation","MGMT methylated → รอดนานกว่า","WHO 2021: glioblastoma = IDH-wildtype grade 4"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจปานกลาง-สูง — สไลด์หน้า 9 ตารางลายมือให้ no Sx = 2 เดือน ตรงตัว · ข้อมูลสมัยใหม่รายงานราว 3–4 เดือน แต่ในช้อยที่ให้ ราว 2 เดือนใกล้ที่สุด ช้อยอื่นห่างกว่ามาก",
mnemonic="<b>‘GBM 2-6-9-11 → Stupp 14.6’</b>",
guide=G_ST+"; "+G_ST5+"; "+G_EANOG,
variants=["GBM ได้ผ่าตัดอย่างเดียว → median ราว 6 เดือน (ลายมือ)","GBM ผ่าตัด + RT 60 Gy + temozolomide → median 14.6 เดือน","GBM ผู้สูงอายุสภาพไม่ดีปฏิเสธการรักษา → supportive care + dexamethasone","GBM MGMT methylated อายุน้อยได้รักษาครบตาม Stupp → median ราว 21 เดือน"])

mk(Q,76,[9],
stem="In the landmark EORTC–NCIC trial, adults with newly diagnosed glioblastoma received radiotherapy with concomitant daily temozolomide followed by six cycles of adjuvant temozolomide. What median overall survival did this regimen achieve?",
opts=["About 6 months","About 9 months","About 12.1 months","About 14.6 months","About 36 months for most patients"],
interp="ถาม median survival ของ <b>Stupp regimen</b> (RT + TMZ พร้อมกัน → TMZ ต่อ 6 รอบ) → <b>14.6 เดือน</b> · ลายมือหน้า 9 ให้ chemo = 11 เดือน ซึ่งเป็นข้อมูลเก่ากว่า",
why="การศึกษา <b>EORTC–NCIC (Stupp 2005)</b> สุ่มผู้ป่วย GBM 573 รายหลังผ่าตัด เทียบ <b>RT 60 Gy อย่างเดียว</b> กับ <b>RT ร่วม temozolomide 75 mg/m² ทุกวัน แล้วให้ TMZ 150–200 mg/m² วันที่ 1–5 ทุก 28 วัน 6 รอบ</b> · กลุ่ม RT + TMZ มี <b>median survival 14.6 เดือน</b> เทียบ <b>12.1 เดือน</b> ในกลุ่ม RT อย่างเดียว · 2-yr survival <b>26.5% vs 10.4%</b> และ 5-yr 9.8% vs 1.9% (Lancet Oncol 2009) · กลายเป็นมาตรฐาน 'Stupp protocol' ที่ EANO 2021 ยังใช้ · ตัวเลข 11 เดือนในลายมือเป็นข้อมูลรุ่นก่อน (ยา nitrosourea) · สไลด์หน้า 9 ลายมือ <b>\"e.g. temozolomide → tx glioblastoma multiforme\"</b> และตาราง <b>\"chemo = 11 mo (บางคนอยู่ได้ 6-10 yr)\"</b>",
wrong={"A":"6 เดือนคือ median survival หลังผ่าตัดอย่างเดียวตามลายมือ ไม่มี RT หรือเคมีบำบัด · จะถูกถ้าเป็นผู้ป่วย GBM ที่ได้รับการผ่าตัดเอาก้อนออกแล้วปฏิเสธการฉายแสงและเคมีบำบัดทั้งหมด",
"B":"9 เดือนคือผ่าตัด + RT ในข้อมูลยุคก่อน temozolomide ตามลายมือ · จะถูกถ้าเป็นผู้ป่วย GBM ในการศึกษายุค 1970s–80s ที่ได้ผ่าตัดแล้วฉายแสงทั้งสมองโดยไม่ได้รับเคมีบำบัด",
"C":"12.1 เดือนคือกลุ่มควบคุมที่ได้ RT 60 Gy อย่างเดียวในการศึกษาเดียวกัน ไม่ใช่กลุ่มที่ได้ temozolomide · จะถูกถ้าเป็นผู้ป่วย GBM หลังผ่าตัดในแขนที่ได้รับ RT 60 Gy อย่างเดียวของ EORTC–NCIC trial",
"E":"36 เดือนนานเกินจริงสำหรับผู้ป่วยส่วนใหญ่ รอดถึง 2 ปีเพียงราวหนึ่งในสี่ · จะถูกถ้าเป็นกลุ่มย่อยที่ดีมาก เช่น อายุน้อย MGMT methylated ผ่าตัดหมด ร่วมกับ TTFields บางรายเท่านั้น"},
trap="ช้อย C (12.1) มาจากการศึกษาเดียวกันจึงคุ้นตา แต่เป็น<b>แขน RT อย่างเดียว</b> · RT + TMZ = <b>14.6 เดือน</b> · ส่วนลายมือ 11 เดือนเป็นข้อมูลยุคก่อน",
summary=["Stupp 2005: RT 60 Gy + TMZ ทุกวัน → TMZ ต่อ 6 รอบ","Median survival 14.6 vs 12.1 เดือน (RT อย่างเดียว)","2-yr 26.5% vs 10.4% · 5-yr 9.8% vs 1.9%","ลายมือหน้า 9: no Sx 2 · Sx 6 · Sx + RT 9 · chemo 11 เดือน (ข้อมูลเก่ากว่า)","MGMT methylated ได้ประโยชน์มากที่สุด","EANO 2021 ยังใช้ Stupp เป็นมาตรฐาน ± TTFields (EF-14: median 20.9 เดือน)","RT 60 Gy/30 ครั้ง + TMZ 75 mg/m² ทุกวัน → TMZ 150–200 mg/m² D1–5 ทุก 28 วัน"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตัวเลข 14.6 เดือนมาจาก Stupp 2005 โดยตรง · สไลด์หน้า 9 ลายมือให้ chemo = 11 เดือน ซึ่งต่ำกว่า เพราะเป็นข้อมูลก่อนยุค temozolomide ควรจำทั้งสองชุดแต่ใช้ 14.6 เป็นปัจจุบัน",
mnemonic="<b>‘Stupp = 14.6 · RT เดี่ยว = 12.1’</b>",
guide=G_ST+"; "+G_ST5,
variants=["GBM หลังผ่าตัดได้ RT 60 Gy อย่างเดียวในการศึกษา Stupp → median 12.1 เดือน","GBM ได้ Stupp protocol ครบ อัตรารอด 2 ปี → ราว 27%","GBM ได้ Stupp ร่วมกับใส่ TTFields ที่ศีรษะ (EF-14) → median ราว 20.9 เดือน","GBM ไม่รักษาใดเลย ได้เพียง supportive care → ราว 2 เดือน (ลายมือ)"])

mk(Q,77,[9],
stem="In historical series from the era before temozolomide, adults with glioblastoma treated with resection followed by radiotherapy, without chemotherapy, had a median survival of roughly how long?",
opts=["About 2 weeks","About 2 months","About 6 months","About 9 months","About 4 years or longer"],
interp="ถาม median survival ของ GBM ที่ได้ <b>ผ่าตัด + RT</b> โดยไม่มีเคมีบำบัด ในยุคก่อน TMZ → ลายมือหน้า 9 <b>Sx + RT = 9 mo</b>",
why="การฉายแสงหลังผ่าตัดเป็นการรักษาเสริมตัวแรกที่พิสูจน์ว่าเพิ่มชีวิตผู้ป่วย GBM · การศึกษาของ <b>Brain Tumor Study Group (Walker 1978)</b> พบ median survival ราว <b>14 สัปดาห์ด้วยการดูแลประคับประคองหลังผ่าตัด</b> และราว <b>35–37 สัปดาห์ (ประมาณ 9 เดือน) เมื่อเพิ่ม RT</b> · ตัวเลขนี้ตรงกับลายมือ · ต่อมาการวางแผนรังสีและการดูแลดีขึ้น แขน RT อย่างเดียวใน Stupp 2005 จึงได้ 12.1 เดือน และเมื่อเพิ่ม temozolomide ได้ 14.6 เดือน · ลำดับในลายมือช่วยจำว่า<b>ทุกขั้นของการรักษาเพิ่มชีวิตทีละไม่กี่เดือน</b> และ GBM ยังไม่หายขาด · สไลด์หน้า 9 ตารางลายมือ <b>\"no Sx = อยู่ได้ 2 mo · Sx = 6 mo · Sx + RT = 9 mo · chemo = 11 mo\"</b>",
wrong={"A":"2 สัปดาห์สั้นเกินไปแม้ไม่ได้รักษา เป็นไปได้เฉพาะผู้ป่วยที่มาด้วย herniation · จะถูกถ้าเป็นผู้ป่วย GBM ที่มาด้วย uncal herniation รูม่านตาขยายข้างเดียว และครอบครัวไม่ต้องการผ่าตัดหรือใส่ท่อช่วยหายใจ",
"B":"2 เดือนเป็น median survival เมื่อไม่ได้รักษาใดเลยตามลายมือ ไม่ใช่เมื่อได้ผ่าตัดและฉายแสง · จะถูกถ้าเป็นผู้ป่วย GBM ที่ปฏิเสธการผ่าตัด RT และเคมีบำบัดทั้งหมด ได้เพียงการดูแลประคับประคอง",
"C":"6 เดือนเป็นผลของการผ่าตัดอย่างเดียวตามลายมือ ยังไม่ได้รวม RT ที่เพิ่มชีวิตอีกราว 3 เดือน · จะถูกถ้าเป็นผู้ป่วย GBM ที่ผ่าตัดเอาก้อนออกได้มาก แล้วไม่ได้รับการฉายแสงหรือเคมีบำบัดต่อ",
"E":"4 ปีนานเกินมากสำหรับ GBM ไม่ว่าจะรักษาแบบใด ใกล้เคียง median ของ glioma เกรดต่ำกว่า · จะถูกถ้าเป็นผู้ป่วย oligodendroglioma IDH-mutant 1p/19q-codeleted grade 3 ที่ได้รับ RT ร่วมกับ PCV"},
trap="ตัวเลขในลายมือเรียงกัน 2-6-9-11 จึงสลับกันง่าย · เทียบเป็นขั้น: ไม่รักษา 2 → <b>ผ่า</b> 6 → <b>ผ่า + RT</b> 9 → <b>เพิ่ม chemo</b> 11 (Stupp ปัจจุบัน 14.6)",
summary=["ลายมือหน้า 9: no Sx 2 เดือน · Sx 6 · Sx + RT 9 · chemo 11 (บางคน 6–10 ปี)","Walker 1978 (BTSG): supportive ~14 สัปดาห์ · + RT ~35–37 สัปดาห์","Stupp 2005: RT อย่างเดียว 12.1 · RT + TMZ 14.6 เดือน","RT มาตรฐาน: 60 Gy ใน 30 ครั้ง","ทุกขั้นเพิ่มชีวิตไม่กี่เดือน · GBM ไม่หายขาด","ผู้สูงอายุ: RT ระยะสั้น 40 Gy/15 ครั้ง ± TMZ ตาม MGMT","หลัง RT ระวัง pseudoprogression ใน 3 เดือนแรก → MRI perfusion"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 9 ลายมือให้ Sx + RT = 9 เดือนตรงตัว และสอดคล้องกับการศึกษา BTSG ของ Walker 1978 ที่รายงานราว 35–37 สัปดาห์ · ปัจจุบันแขน RT อย่างเดียวได้ราว 12 เดือน",
mnemonic="<b>‘0 → 2 · มีด → 6 · มีด+แสง → 9 · +ยา → 11 · Stupp → 14.6’</b>",
guide=G_WAL+"; "+G_ST,
variants=["GBM ได้ผ่าตัดเอาก้อนออกอย่างเดียวไม่รับการรักษาต่อ → ราว 6 เดือน (ลายมือ)","GBM ไม่รับการรักษาใดเลย → ราว 2 เดือน (ลายมือ)","GBM ผ่าตัดแล้ว RT 60 Gy + temozolomide ตาม Stupp → 14.6 เดือน","GBM ผู้สูงอายุ RT 40 Gy ใน 15 ครั้ง + TMZ → รอดนานกว่า RT อย่างเดียว"])

mk(Q,78,[10],
stem="Which glioma subtype is the most malignant?",
opts=["Pilocytic astrocytoma","Glioblastoma","Oligodendroglioma with 1p and 19q codeletion","Subependymal giant cell astrocytoma","Myxopapillary ependymoma of the filum terminale"],
interp="ถาม glioma ชนิดที่<b>ร้ายที่สุด</b> ในบรรดาชนิดย่อยของ glioma → ลายมือหน้า 10 <b>GBM = WHO grade IV → malignant สุด</b> ส่วนช้อยอื่นเป็นก้อนเกรดต่ำ",
why="Glioma แบ่งตามเซลล์ต้นกำเนิดเป็น astrocytoma, oligodendroglioma, ependymoma และ <b>glioblastoma</b> · GBM มีลักษณะทางพยาธิของเกรดสูงสุดครบ: เซลล์แบ่งตัวมาก ผิดรูป <b>microvascular proliferation</b> และ <b>necrosis (pseudopalisading)</b> · WHO 2021 จัดเป็น <b>glioblastoma, IDH-wildtype, CNS WHO grade 4</b> (ใช้เลขอารบิก) และวินิจฉัยได้แม้ภาพดูเกรดต่ำถ้ามี TERT promoter mutation, EGFR amplification หรือ +7/−10 · เป็น primary malignant brain tumor ที่พบบ่อยที่สุดในผู้ใหญ่ อายุเฉลี่ยราว 64 ปี พยากรณ์แย่ที่สุด median 14.6 เดือนแม้ได้ Stupp · ช้อยอื่นเป็นก้อนเกรด 1–2 หรือ 3 · สไลด์หน้า 10 ลายมือ GBM <b>\"= WHO grade IV → malignant สุด\"</b>",
wrong={"A":"Pilocytic astrocytoma เป็น WHO grade 1 ขอบชัด (circumscribed) พบในเด็ก เอาออกหมดหายขาด · จะถูกถ้าเป็นเด็กอายุ 8 ปีเดินเซ มีก้อน cerebellum เป็นถุงน้ำร่วมกับ nodule ที่ enhance ชัด",
"C":"Oligodendroglioma IDH-mutant 1p/19q-codeleted มีพยากรณ์ดีที่สุดใน diffuse glioma ผู้ใหญ่ ตอบสนองต่อ RT + PCV ดี · จะถูกถ้าเป็นผู้ป่วยอายุ 40 ปีชักครั้งแรก ก้อน frontal มี calcification และอยู่ได้นานกว่า 10 ปี",
"D":"SEGA เป็นก้อน grade 1 ข้าง foramen of Monro ในผู้ป่วย tuberous sclerosis รักษาด้วย everolimus หรือผ่าตัด · จะถูกถ้าเป็นเด็ก tuberous sclerosis มี facial angiofibroma ชัก และก้อนข้าง foramen of Monro อุด CSF",
"E":"Myxopapillary ependymoma ที่ filum terminale เป็น grade 2 ใน WHO 2021 โตช้า ผ่าตัดเอาออกได้พยากรณ์ดี · จะถูกถ้าเป็นผู้ป่วยอายุ 35 ปีปวดหลังร้าวลงขา MRI พบก้อนที่ conus/filum terminale"},
trap="ช้อยยาวที่มีศัพท์ molecular (1p/19q) ดูน่ากลัว · แต่ ‘ร้ายที่สุด’ = <b>glioblastoma (grade 4)</b> ส่วน oligodendroglioma codeleted กลับพยากรณ์ดีที่สุด",
summary=["Glioma histological subtype: astrocytoma · oligodendroglioma · ependymoma · GBM (สไลด์หน้า 10)","GBM = WHO grade IV → malignant สุด (ลายมือ)","WHO 2021: glioblastoma = IDH-wildtype grade 4 · เลขอารบิก","ลักษณะ: microvascular proliferation · necrosis · หรือ TERT/EGFR/+7−10","ถ้า astro/oligo/ependymoma turn grade = anaplastic (grade III) (ลายมือ)","Pilocytic astrocytoma = grade 1 · เอาออก = หายขาด"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 10 ลายมือไฮไลต์ GBM = WHO grade IV → malignant สุด · WHO 2021 เปลี่ยนชื่อเป็น glioblastoma, IDH-wildtype, CNS WHO grade 4 แต่ยังเป็นเกรดสูงสุดเหมือนเดิม",
mnemonic="<b>‘Grade 4 = GBM = ร้ายสุด (Glio-Bad-Most)’</b>",
guide=G_WHO+"; "+G_EANOG,
variants=["ก้อน grade 4 ที่มี IDH mutation ในผู้ป่วยอายุ 35 ปี → astrocytoma IDH-mutant grade 4","ก้อนเกรดต่ำแต่มี EGFR amplification + IDH-wildtype → glioblastoma","เด็กมีก้อน cerebellum cyst + mural nodule → pilocytic astrocytoma grade 1","ก้อน frontal มี calcification + 1p/19q codeletion → oligodendroglioma"])

mk(Q,79,[10],
stem="In the older WHO grading system for gliomas, anaplastic astrocytoma corresponds to which grade?",
opts=["Grade I","Grade II","Grade III","Grade IV","Not graded because it is benign"],
interp="ถามเกรดของ <b>anaplastic astrocytoma</b> ในระบบ WHO เดิม → ลายมือหน้า 10 <b>ถ้า turn grade = anaplastic + ชื่อ tumor (WHO grade III)</b>",
why="ระบบ WHO เดิม (ก่อน 2021) ใช้คำว่า <b>anaplastic</b> นำหน้าชื่อ glioma ที่<b>ยกระดับจากเกรดต่ำ</b> เช่น anaplastic astrocytoma, anaplastic oligodendroglioma, anaplastic ependymoma = <b>WHO grade III</b> · มีเซลล์แบ่งตัวมาก (mitosis) และ nuclear atypia แต่<b>ยังไม่มี necrosis หรือ microvascular proliferation</b> ซึ่งถ้ามีจะเป็น grade IV (GBM) · รักษาด้วยผ่าตัดแล้ว RT + temozolomide (CATNON) · <b>WHO 2021</b> เลิกใช้คำว่า anaplastic: ก้อนนี้กลายเป็น <b>astrocytoma, IDH-mutant, CNS WHO grade 3</b> (เลขอารบิก ให้เกรดภายในชนิดเดียวกัน) ส่วนถ้าเป็น IDH-wildtype และมีลักษณะ molecular ของ GBM จะจัดเป็น glioblastoma · สไลด์หน้า 10 ลายมือวงเล็บรวม astro/oligo/ependymoma <b>\"ถ้า turn grade = anaplastic + ชื่อ tumor (WHO grade III)\"</b>",
wrong={"A":"Grade I คือก้อนขอบชัดแบ่งตัวน้อย ผ่าตัดเอาออกหมดหายขาด เช่น pilocytic astrocytoma · จะถูกถ้าเป็นเด็กที่มีก้อน cerebellum ลักษณะถุงน้ำมี nodule ที่ enhance ชัด ผ่าตัดเอาออกหมดแล้วไม่ต้องรักษาต่อ",
"B":"Grade II คือ diffuse astrocytoma เกรดต่ำ แทรกซึมแต่แบ่งตัวน้อย ไม่มี anaplasia · จะถูกถ้าเป็นผู้ป่วยอายุ 30 ปีชักครั้งแรก ก้อน frontal ไม่ enhance สว่างใน FLAIR ผลชิ้นเนื้อเป็น diffuse astrocytoma",
"D":"Grade IV คือ glioblastoma ที่มี necrosis และ microvascular proliferation เพิ่มจาก anaplasia · จะถูกถ้าเป็นผู้ป่วยอายุ 65 ปีที่มีก้อน ring enhance ขอบหนาไม่สม่ำเสมอ ตรงกลางตาย ข้าม corpus callosum",
"E":"Anaplastic หมายถึงเซลล์เสียการแบ่งแยกเป็นเซลล์ร้าย จึงไม่ใช่ก้อน benign ทุก glioma ได้รับเกรด · ไม่มีสถานการณ์ใดที่ glioma ชนิด anaplastic ถือเป็นก้อน benign ไม่ได้รับเกรด เพราะคำนี้บ่งความร้ายโดยตรง"},
trap="คำว่า anaplastic ฟังร้ายจนชวนตอบ Grade IV · จำว่า <b>anaplastic = III</b> (แบ่งตัวมาก) · <b>IV ต้องมี necrosis/หลอดเลือดงอกใหม่</b> = GBM",
summary=["ถ้า astro/oligo/ependymoma turn grade = anaplastic + ชื่อ tumor (WHO grade III) (ลายมือหน้า 10)","GBM = WHO grade IV → malignant สุด (ลายมือ)","Grade III: mitosis + atypia · Grade IV: + necrosis/microvascular proliferation","WHO 2021 เลิกคำว่า anaplastic · ใช้เลขอารบิก ให้เกรดภายในชนิด","Anaplastic astrocytoma → astrocytoma, IDH-mutant, grade 3","GBM อาจเกิดเองแต่แรก หรือ turn มาจาก low grade ซึ่ง prognosis ดีกว่า (ลายมือ)"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 10 ลายมือให้ anaplastic = WHO grade III ตรงตัว · ตาม WHO 2021 ก้อนนี้เปลี่ยนชื่อเป็น astrocytoma, IDH-mutant, CNS WHO grade 3 เกรดเท่าเดิมแต่ไม่ใช้คำว่า anaplastic แล้ว",
mnemonic="<b>‘Anaplastic = A ข้ามมา 3 · ตาย + หลอดเลือด = 4’</b>",
guide=G_WHO+"; "+G_EANOG,
variants=["Astrocytoma IDH-mutant มี mitosis มาก ไม่มี necrosis → grade 3","Astrocytoma IDH-mutant มี necrosis หรือ CDKN2A/B homozygous deletion → grade 4","Oligodendroglioma IDH-mutant 1p/19q-codeleted เซลล์แบ่งตัวมาก → grade 3 รักษา RT + PCV","Diffuse glioma IDH-wildtype มี TERT mutation → glioblastoma grade 4"])

mk(Q,80,[10,11],
stem="Under the 2021 WHO classification of central nervous system tumors, the diagnosis glioblastoma is reserved for which adult diffuse glioma?",
opts=["IDH-mutant astrocytoma with necrosis","IDH-wildtype diffuse astrocytic glioma","IDH-mutant tumor with 1p and 19q codeletion","Any grade 4 glioma regardless of molecular status","Circumscribed astrocytic glioma in a child"],
interp="ถามว่า WHO 2021 ใช้ชื่อ <b>glioblastoma</b> กับก้อนใด → <b>IDH-wildtype</b> (grade 4) · สไลด์หน้า 11 แบ่ง WHO 2021 เป็น adult-type diffuse gliomas และกลุ่มอื่น",
why="WHO 2021 (CNS5) จัด <b>adult-type diffuse gliomas</b> เหลือ 3 ชนิด: (1) <b>astrocytoma, IDH-mutant</b> grade 2–4 (2) <b>oligodendroglioma, IDH-mutant and 1p/19q-codeleted</b> grade 2–3 (3) <b>glioblastoma, IDH-wildtype</b> grade 4 · คำว่า glioblastoma จึงใช้<b>เฉพาะ IDH-wildtype</b> · ก้อน IDH-wildtype diffuse astrocytic glioma ในผู้ใหญ่ที่มี necrosis/microvascular proliferation <b>หรือ</b>มี <b>TERT promoter mutation, EGFR amplification หรือ +7/−10</b> = glioblastoma แม้ภาพดูเกรดต่ำ · ส่วน 'secondary GBM' เดิมที่ IDH-mutant กลายเป็น <b>astrocytoma, IDH-mutant, grade 4</b> พยากรณ์ดีกว่า · สไลด์หน้า 10 ลายมือ GBM <b>\"= WHO grade IV → malignant สุด\"</b> และหน้า 11 <b>WHO 2021 1) adult-type diffuse gliomas</b>",
wrong={"A":"IDH-mutant astrocytoma ที่มี necrosis เดิมเรียก secondary GBM แต่ WHO 2021 เรียก astrocytoma, IDH-mutant, grade 4 · จะถูกถ้าเป็นผู้ป่วยอายุ 38 ปีที่เคยเป็น diffuse astrocytoma แล้วก้อนกลับมามี necrosis และตรวจพบ IDH1 R132H",
"C":"IDH-mutant ร่วมกับ 1p/19q codeletion คือ oligodendroglioma ไม่ใช่ glioblastoma และพยากรณ์ดีที่สุด · จะถูกถ้าเป็นผู้ป่วยอายุ 42 ปีชักครั้งแรก ก้อน frontal มี calcification ตรวจพบ IDH mutation และ 1p/19q codeletion",
"D":"WHO 2021 ไม่ตั้งชื่อจากเกรดอย่างเดียว ก้อน grade 4 อาจเป็น astrocytoma IDH-mutant หรือ diffuse midline glioma · ไม่มีสถานการณ์ใดที่ WHO 2021 เรียกทุก grade 4 glioma ว่า glioblastoma เพราะตั้งชื่อตาม molecular",
"E":"Circumscribed astrocytic glioma เป็นกลุ่มที่ 4 ใน WHO 2021 เช่น pilocytic astrocytoma ขอบชัด ผ่าตัดหายขาดได้ · จะถูกถ้าเป็นเด็กที่มีก้อน cerebellum เป็นถุงน้ำร่วมกับ mural nodule ผ่าตัดเอาออกหมดแล้วหายขาด"},
trap="ช้อย A ใช้คุณลักษณะเดิมของ GBM (necrosis) ล่อ · WHO 2021 ตั้งชื่อด้วย <b>IDH</b> ก่อน: IDH-mutant + necrosis = <b>astrocytoma grade 4</b> · glioblastoma = <b>IDH-wildtype เท่านั้น</b>",
summary=["WHO 2021: 1) adult-type diffuse · 2) pediatric low-grade · 3) pediatric high-grade · 4) circumscribed astrocytic (สไลด์หน้า 11)","Adult-type diffuse: astrocytoma IDH-mut (2–4) · oligodendroglioma IDH-mut 1p/19q-codel (2–3) · glioblastoma IDH-wt (4)","Glioblastoma = IDH-wildtype + necrosis/MVP หรือ TERT/EGFR/+7−10","Secondary GBM เดิม → astrocytoma IDH-mutant grade 4 (prognosis ดีกว่า)","ไม่ใช้ multiforme/anaplastic · เลขอารบิก","GBM = WHO grade IV → malignant สุด (ลายมือหน้า 10)"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 11 แสดงกลุ่ม WHO 2021 และสไลด์หน้า 10 ลายมือให้ GBM เกรดสูงสุด · Louis 2021 (WHO CNS5) กำหนดชัดว่า glioblastoma ใช้กับ IDH-wildtype เท่านั้น",
mnemonic="<b>‘GBM = IDH ป่า (wildtype) · IDH กลาย = astro/oligo’</b>",
guide=G_WHO+"; "+G_EANOG,
variants=["ก้อน IDH-wildtype ไม่มี necrosis แต่มี TERT promoter mutation ในผู้ใหญ่ → glioblastoma","ก้อน IDH-mutant มี CDKN2A/B homozygous deletion → astrocytoma IDH-mutant grade 4","ก้อน IDH-mutant ATRX loss ไม่มี 1p/19q codeletion → astrocytoma","เด็กมีก้อน pons H3 K27-altered → diffuse midline glioma (pediatric-type high-grade)"])

save(Q,'parts/fill/l99.08_r08.json')
