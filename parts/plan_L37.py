# สร้าง parts/PLAN_L37.json + parts/L37_orig.json (ประเด็น + มุมโจทย์ 100 ข้อ) · L37 PLASTIC · Cancer of Oral Cavity (Subspe · term 20 ธ.ค. 2026) · แม่แบบ parts/plan_L33_1.py
import json,random
P={ # id: (pages, level, desc)
# ── เคสนำ + ขอบเขต
'A1':([2,15],'M','เคสนำ p2 ชาย 63 painless ulcerative mass ลิ้นซ้าย → incisional biopsy ยืนยัน SCC + DOI ก่อนวางแผน'),
'A2':([3],'M','ขอบเขต oral cavity: vermilion → รอยต่อเพดานแข็ง/อ่อน · circumvallate papillae · anterior tonsillar pillar · เลยไป = oropharynx (ลายมือ) · ✏ circumvallet → circumvallate'),
'A3':([3],'m','subsites: lip mucosa · buccal · alveolar ridge บน/ล่าง · RMT · hard palate · FOM · oral tongue (soft palate/base of tongue/tonsil = oropharynx)'),
'A4':([3],'m','embryology: ectoderm ของ branchial arch ที่ 1 และ 2'),
# ── Risk
'B1':([4],'M','alcohol + tobacco = major risk เสริมกันแบบทวีคูณ · เหล้าอย่างเดียวก็เสี่ยง'),
'B2':([4],'M','betel quid (หมาก) irritant ต่อเยื่อบุ (ลายมือ) · areca nut = carcinogen · พบมากในเอเชียใต้/ตะวันออกเฉียงใต้ · สัมพันธ์ OSF/buccal'),
'B3':([4],'m','! formaldehyde (อาชีพ) ↔ nasopharynx/sinonasal มากกว่า oral cavity'),
'B4':([4],'m','immune defence: HIV · transplant (ลายมือ)'),
'B5':([4],'M','HPV 16/18 (ลายมือ) · ! HPV → oropharynx มากกว่า oral cavity · p16 ไม่ใช้ stage oral cavity'),
'B6':([4],'m','genetic/familial: Fanconi anemia · dyskeratosis congenita · ผู้ป่วยอายุน้อยไม่มี risk'),
# ── Field cancerization
'C1':([5],'M','field cancerization (Braakhuis 2003): mucosa ที่ exposed to carcinogen มี genetic/epigenetic alteration → second primary · ต้องตรวจ UADT ทั้งหมด + ติดตามตลอด'),
'C2':([6],'M','second primary tumor: ห่าง > 2 cm หรือ > 3 ปี · local recurrence vs second field tumour vs second primary'),
# ── OPMD
'D1':([7],'M','OPMD ในสไลด์: leukoplakia · erythroplakia · submucous fibrosis (WHO 2021 มีมากกว่านี้)'),
'D2':([8],'M','leukoplakia: white plaque (ลายมือ ขาวนูน vs patch เรียบ) diagnosis of exclusion · ไม่เช็ดออก · MT ~1%/ปี · MT รวม ~9.8%'),
'D3':([8],'M','! leukoplakia: งด risk factor + ประเมินซ้ำ ~2 สัปดาห์ แล้ว biopsy (ลายมือ F/U 2–3 เดือน) · high-risk site/non-homogeneous → biopsy ทันที'),
'D4':([8],'m','Banoczy 670 ราย 3 ปี: หาย 31% ดีขึ้น 30% คงที่ 25% ลาม 7.5% → SCC 6%'),
'D5':([9],'M','erythroplakia: fiery red patch · MT 14–50% · 51% invasive 40% CIS → เจอแล้ว biopsy/ตัดทันที ไม่ F/U'),
'D6':([10],'M','OSF: fibroelastic change + epithelial atrophy → trismus กินไม่ได้ · ผู้เคี้ยวหมาก · MT 0.5–4.5%/ปี'),
# ── Presentation + exam
'E1':([11],'M','non-healing ulcer: aphthous หาย 7–14 วัน · แผลทั่วไปควรหายใน 3 สัปดาห์ → ไม่หาย biopsy'),
'E2':([11],'m','trismus < 35 mm = masticator/pterygoid · neck mass = LN met (ลายมือ) · persistent pain'),
'E3':([11],'m','ฟันโยก/เลือดออกไม่ทราบสาเหตุ → นึกถึง alveolar ridge CA ก่อนถอนฟัน'),
'E4':([12],'m','ตรวจช่องปากเป็นระบบ: ดู/คลำ/เคาะ (ฟัน) ไม่ค่อยฟัง · ยกลิ้นดูใต้ลิ้น · ไม้กดดู buccal/gingiva'),
'E5':([13],'M','bimanual palpation: มือถนัดในปาก อีกมือใต้คาง → FOM/submandibular · คลำ mass/induration ชัดขึ้น'),
# ── Workup
'F1':([14],'M','clinical evaluation: H&P · biopsy · FNA node · imaging · endoscopy (bronchoscope/esophagoscope/DL) ใน high risk เช่นกลืนติด → synchronous primary'),
'F2':([14,15],'M','incisional biopsy = most oral CA (ได้ DOI + differentiation) · excisional = ตัดหมด ถ้า CA ต้องได้ margin · ห้ามใช้คำย่ออ่านไม่ชัด p14 ตัดสิน'),
'F3':([15],'M','FNA สำหรับต่อมน้ำเหลืองคอ (ไม่ทำ open biopsy)'),
'G1':([16],'M','imaging: contrast CT = standard (ลายมือ) · MRI ดู soft tissue/DOI/perineural'),
'G2':([16],'m','Panorex (panoramic view) เมื่อสงสัย mandibular invasion + dental evaluation'),
'G3':([16],'M','! CXR → CT chest หรือ PET/CT (stage III–IV) · PET false + จาก inflammation (ลายมือ)'),
# ── Staging
'H1':([17],'M','AJCC 8th T: ขนาด + DOI (T1 ≤ 2 cm DOI ≤ 5 · T2 · T3 · T4a > 4 cm DOI > 10) · DOI ≠ tumor thickness'),
'H2':([17],'m','T4a cortical bone/maxillary sinus/skin หน้า · T4b masticator space/pterygoid plates/skull base/ICA · superficial erosion tooth socket ไม่ใช่ T4'),
'H3':([17],'M','pN: N1 single ipsi ≤ 3 cm ENE− · pN2a ≤ 3 cm ENE+ · N3b ENE+ > 3 cm/หลายต่อม'),
'H4':([18],'M','stage group: I T1N0 · II T2N0 · III T3 หรือ N1 · IVA T4a/N2 · IVB T4b/N3 · IVC M1'),
'H5':([18],'m','histologic grade G1 well · G2 moderately · G3 poorly differentiated'),
# ── Behavior + treatment
'I1':([19],'M','behavior: local invasion → Sx · lymphatic → regional control (SLNB, dissection) · hematogenous → chemo/target'),
'I2':([20],'M','modalities: surgery + RT = main Rx (ลายมือ) · ! immunotherapy = pembrolizumab (R/M · perioperative KEYNOTE-689 CPS ≥ 1) ไม่ใช่ tumor vaccine'),
'I3':([21],'M','R0 clear margin → wide excision ห่าง 1 cm (SCC ในช่องปาก) vs 0.5 cm BCC (ลายมือ) · pathologic clear ≥ 5 mm · close < 5 mm'),
'I4':([21],'m','goal: restore speech/swallowing/mastication + appearance · balance aggressive Rx กับ morbidity'),
'J1':([22],'M','therapeutic ND = มี met แล้ว · elective = ยังคลำไม่เจอ (micrometastasis) · END เมื่อ DOI > 3 mm (D\'Cruz NEJM 2015 OS 80 vs 67.5%)'),
'J2':([22],'m','wide excision = ตัดก้อนพร้อมเนื้อปกติรอบ · ร่วมกับ neck dissection'),
'J3':([23],'M','CND ระดับ I–V · RND ตัด SAN + IJV + SCM (ไม่ตัด carotid) · MRND เก็บอย่างน้อย 1 ใน 3'),
'J4':([23],'M','SAN เลี้ยง SCM + trapezius → ตัดแล้ว shoulder dysfunction'),
'J5':([23],'m','✏ ตัด IJV 2 ข้างพร้อมกัน → หน้าบวม/ICP สูง/สมองบวม (ลายมือเขียน stroke) · SCM คลุม vital organ'),
'K1':([24],'M','! surgery preferred ระยะแรก (ไม่ใช่ definitive RT) · adjuvant RT: pT3–4 · N2–3 · PNI · LVI · close margin · ENE/margin+ → postop CRT cisplatin'),
'K2':([24],'m','ข้อเสีย RT (ลายมือ): fibrosis · CA ในอนาคต · ไม่รู้ staging/histology จริง · ! preop RT ไม่ใช่มาตรฐาน'),
'K3':([25],'M','palliative RT: บรรเทาปวด/เลือดออก ชะลอโรค ไม่หวังหายขาด · SE mucositis/dermatitis/ORN'),
'K4':([25],'m','osteoradionecrosis = กระดูกตายหลัง RT · ป้องกันด้วยประเมินฟันก่อนฉาย'),
'L1':([26],'M','chemo cisplatin-based · concurrent กับ RT · ! neoadjuvant chemo ไม่ใช่มาตรฐาน'),
'L2':([27],'M','cisplatin SE: nephrotoxicity · ototoxicity · myelosuppression (WBC↓) · N/V'),
# ── Surgery images
'M1':([28],'m','marginal mandibulectomy = ตัดบางส่วน (เก็บขอบล่าง) เมื่อก้อนชิดกระดูกไม่ invade · invade → segmental'),
'M2':([29,30],'m','เอา flap ที่ขา (ALT free flap) มาสร้างลิ้นหลัง glossectomy'),
'M3':([29,30,31,32],'m','free flap: เลาะพร้อม pedicle ต่อหลอดเลือดกับเส้นเลือดที่คอ (microvascular) · เย็บเข้าที่ลิ้น/FOM ร่วม neck dissection'),
'M4':([28,33,34],'m','lip-split approach เปิดเข้าช่องปากส่วนหลัง · แผลริมฝีปาก/คาง · ผลลิ้นที่สร้างใหม่'),
# ── Subsites
'N1':([35],'M','lip: lower lip 95% best prognosis · ! "most common" → AJCC แยก vermilion cutaneous SCC · wedge excision ≤ 1/3 ปิดตรง'),
'N2':([36],'M','alveolar ridge: 63% mandibular body (ลายมือ gravity) · ลามเข้า dental socket → bone invasion'),
'N3':([37],'M','tongue: ! สไลด์ 2nd most common → ลิ้นพบบ่อยสุดใน oral cavity · painful ulcer/exophytic · 75% posterolateral · radial forearm flap'),
'N4':([38],'M','FOM (ใต้ลิ้น): ชิด mandible + submandibular duct · ใกล้กลาง → ต่อมคอสองข้าง · bimanual'),
'N5':([39],'m','buccal mucosa: ผู้เคี้ยวหมาก · ทะลุแก้ม/trismus'),
'N6':([40],'M','RMT: poor prognosis · หลังฟันกรามล่างซี่สุดท้าย ชิด mandible/pterygoid · Panorex film'),
'N7':([41],'M','hard palate: SCC most common · ulcer/exophytic · torus palatinus = normal variation กลางเพดาน ไม่ใช่ CA (ลายมือน้ำเงิน)'),
'O1':([42],'M','take home: early detection + prevention · tobacco/alcohol/betel · surgery primary · neck node = critical predictor of OS/recurrence · MDT'),
}
A=[ # (ข้อ, ประเด็น, หน้า, มุม)
(0,'A1',[2,15],'เคสนำ ชาย 63 แผลก้อนไม่เจ็บขอบลิ้นซ้าย ขั้นต่อไป → incisional biopsy'),
(0,'A1',[2,15],'(trick) ก้อนไม่เจ็บจึงน่าจะไม่ร้าย นัดดู → painless mass เป็นอาการของมะเร็ง ต้อง biopsy'),
(0,'A2',[3],'ก้อนที่โคนลิ้นหลังแนว circumvallate papillae → oropharynx ไม่ใช่ oral cavity'),
(0,'A2',[3],'(สั้น) ขอบบนของ oral cavity → รอยต่อเพดานแข็งกับเพดานอ่อน'),
(0,'A3',[3],'ตำแหน่งใดไม่อยู่ใน oral cavity → tonsil/soft palate · RMT อยู่ใน'),
(0,'A4',[3],'(สั้น) เยื่อบุช่องปากเจริญจาก → ectoderm ของ branchial arch ที่ 1 และ 2'),
(0,'B1',[4],'ชายสูบบุหรี่ + ดื่มหนัก → ความเสี่ยงเสริมกันแบบทวีคูณ'),
(0,'B1',[4],'ชายเลิกบุหรี่แล้วแต่ดื่มหนักทุกวัน → แอลกอฮอล์ยังเป็นปัจจัยเสี่ยงอิสระ'),
(0,'B2',[4],'หญิงสูงอายุเคี้ยวหมากทุกวัน ก้อนกระพุ้งแก้ม → betel quid'),
(0,'B2',[4],'(สั้น) ส่วนประกอบของหมากที่ก่อมะเร็ง → areca nut'),
(0,'B3',[4],'(trick) พนักงานเก็บศพสัมผัส formaldehyde มีก้อนหลังโพรงจมูก → nasopharynx มากกว่า oral cavity'),
(0,'B4',[4],'ผู้ป่วยปลูกถ่ายไตกินยากดภูมิ แผลขอบลิ้นไม่หาย → immunosuppression'),
(0,'B5',[4],'HPV 16 สัมพันธ์มะเร็งตำแหน่งใดมากที่สุด → oropharynx (tonsil/base of tongue)'),
(0,'B5',[4],'(trick) ชายแผลขอบลิ้น p16 บวก → ยัง stage แบบ oral cavity ไม่ลดการรักษา'),
(0,'B6',[4],'ชายอายุน้อยเป็น Fanconi anemia มีมะเร็งลิ้น → genetic factor'),
(0,'C1',[5],'ผู้ป่วยรักษามะเร็งลิ้นแล้ว ทำไมต้องตรวจเยื่อบุทั้งหมดตลอดชีวิต → field cancerization'),
(0,'C1',[5],'(สั้น) field cancerization คือ → เยื่อบุที่สัมผัสสารก่อมะเร็งมี genetic alteration'),
(0,'C2',[6],'มะเร็งใหม่ห่างแผลเดิม 4 cm ที่ 4 ปี → second primary tumor'),
(0,'C2',[6],'(trick) ก้อนใหม่ห่างรอยแผล 1 cm ที่ 8 เดือน → local recurrence ไม่ใช่ second primary'),
(0,'D1',[7],'รอยโรคใดเป็น OPMD → leukoplakia/erythroplakia/OSF ไม่ใช่ aphthous'),
(0,'D1',[7],'(สั้น) OPMD ที่เสี่ยงกลายเป็นมะเร็งสูงสุด → erythroplakia'),
(0,'D2',[8],'คราบขาวเช็ดไม่ออก หาสาเหตุอื่นไม่ได้ → leukoplakia · MT ~1%/ปี'),
(0,'D2',[8],'(trick) คราบขาวเช็ดออกได้ในผู้ใช้ยาพ่นสเตียรอยด์ → candidiasis ไม่ใช่ leukoplakia'),
(0,'D3',[8],'leukoplakia homogeneous ในคนสูบบุหรี่ → งดบุหรี่ ประเมินซ้ำ ~2 สัปดาห์ ไม่หาย biopsy'),
(0,'D3',[8],'leukoplakia ใต้ลิ้น/พื้นปาก ผิวขรุขระปนแดง → biopsy ทันที'),
(0,'D4',[8],'(สั้น) Banoczy ติดตาม 3 ปี กลายเป็น SCC → 6%'),
(0,'D5',[9],'รอยแดงสดกำมะหยี่ที่เพดานอ่อน → erythroplakia → biopsy/ตัดทันที'),
(0,'D5',[9],'(สั้น) พยาธิของ erythroplakia ส่วนใหญ่ → invasive carcinoma 51%'),
(0,'D6',[10],'ผู้เคี้ยวหมาก อ้าปากได้น้อยลงเรื่อย ๆ เยื่อบุซีดตึง → OSF'),
(0,'D6',[10],'(trick) OSF เป็นแค่พังผืดไม่ต้องติดตาม → MT 0.5–4.5%/ปี ต้องเฝ้าระวัง'),
(0,'E1',[11],'แผลลิ้น 5 สัปดาห์ไม่หาย → biopsy (แผลทั่วไปหายใน 3 สัปดาห์)'),
(0,'E1',[11],'(สั้น) aphthous ulcer มักหายใน → 7–14 วัน'),
(0,'E2',[11],'(สั้น) มะเร็งช่องปากอ้าปากได้ < 35 mm → trismus จาก masticator/pterygoid'),
(0,'E3',[11],'ชายสูบบุหรี่ฟันกรามล่างโยก เลือดออกเหงือก → biopsy ก่อนถอนฟัน'),
(0,'E4',[12],'ตรวจช่องปากเป็นระบบ → ดู คลำ เคาะฟัน ยกลิ้น ไม้กดดูกระพุ้งแก้ม'),
(0,'E5',[13],'ก้อนพื้นช่องปาก ประเมินความลึกด้วย → bimanual palpation'),
(0,'E5',[13],'(สั้น) bimanual palpation มือในปากใช้ → มือข้างถนัด อีกมือรองใต้คาง'),
(0,'F1',[14],'มะเร็งลิ้นที่กลืนติด → esophagoscopy หา synchronous primary'),
(0,'F1',[14],'(trick) ทุกรายต้องทำ panendoscopy เสมอ → ทำในกลุ่มเสี่ยงสูง/มีอาการ'),
(0,'F2',[14,15],'แผลขอบลิ้น 3 cm → incisional biopsy ได้ DOI และ differentiation'),
(0,'F2',[14],'ก้อนเล็ก 5 mm → excisional biopsy ต้องได้ margin ถ้าเป็นมะเร็ง'),
(0,'F3',[15],'(สั้น) ต่อมน้ำเหลืองคอ 2 cm ในมะเร็งลิ้น → FNA'),
(0,'F3',[15],'(trick) ตัดต่อมน้ำเหลืองคอออกทั้งก้อนเพื่อวินิจฉัย → ไม่ควร ใช้ FNA'),
(0,'G1',[16],'imaging มาตรฐานของ primary + คอ → contrast CT'),
(0,'G1',[16],'(สั้น) ดู soft tissue ลิ้น/perineural ได้ดีสุด → MRI'),
(0,'G2',[16],'ก้อนสันเหงือกล่าง สงสัยกินกระดูก + ประเมินฟัน → Panorex'),
(0,'G3',[16],'stage IVA หา distant metastasis → CT chest/PET-CT ไม่ใช่ CXR'),
(0,'G3',[16],'(trick) PET จับสารที่ต่อมคอหลัง biopsy/ติดเชื้อ → false positive จาก inflammation'),
(0,'H1',[17],'ก้อน 1.8 cm DOI 7 mm → T2'),
(0,'H1',[17],'(trick) ก้อน 1.5 cm หนา 12 mm แต่ DOI 4 mm → T1 (DOI ไม่ใช่ความหนา)'),
(0,'H2',[17],'(สั้น) มะเร็งลุกลาม masticator space/pterygoid plates → T4b'),
(0,'H3',[17],'ต่อมเดียวข้างเดียวกัน 2.5 cm ENE ลบ → N1'),
(0,'H3',[17],'(trick) ต่อม 2 cm ENE บวกทางพยาธิ → pN2a ไม่ใช่ N1'),
(0,'H4',[18],'T2N1M0 → stage III'),
(0,'H4',[18],'(สั้น) T4aN0M0 → stage IVA'),
(0,'H5',[18],'(สั้น) poorly differentiated → G3'),
(0,'I1',[19],'ทางกระจายหลักของมะเร็งช่องปาก → lymphatic → regional control'),
(0,'I1',[19],'(สั้น) hematogenous metastasis ควบคุมด้วย → chemo/target therapy'),
(0,'I2',[20],'การรักษาหลักของมะเร็งช่องปากที่ผ่าตัดได้ → surgery (± RT)'),
(0,'I2',[20],'(trick) immunotherapy ในมะเร็งช่องปากหมายถึง tumor vaccine → pembrolizumab (PD-1)'),
(0,'I3',[21],'(สั้น) ขอบตัด gross ของ SCC ในช่องปาก → 1 cm'),
(0,'I3',[21],'(trick) ขอบพยาธิ 3 mm ถือว่า clear → close margin (< 5 mm)'),
(0,'I4',[21],'เป้าหมายการสร้างใหม่หลังตัดลิ้น → พูด กลืน เคี้ยว + สมดุลกับ morbidity'),
(0,'J1',[22],'T2 ลิ้น cN0 DOI 6 mm → elective neck dissection'),
(0,'J1',[22],'(สั้น) therapeutic neck dissection คือ → ทำเมื่อมี nodal metastasis แล้ว'),
(0,'J2',[22],'wide excision หมายถึง → ตัดก้อนพร้อมเนื้อปกติรอบเป็นขอบ'),
(0,'J3',[23],'RND ตัดอะไรบ้าง → ต่อม I–V + SAN + IJV + SCM ไม่ตัด carotid'),
(0,'J3',[23],'(trick) MRND ต้องเก็บไว้ครบทั้งสาม → เก็บอย่างน้อยหนึ่ง'),
(0,'J4',[23],'หลัง RND ยกไหล่ไม่ขึ้น ไหล่ตก → SAN → trapezius'),
(0,'J4',[23],'(สั้น) SAN เลี้ยงกล้ามเนื้อ → SCM และ trapezius'),
(0,'J5',[23],'ตัด IJV สองข้างพร้อมกัน → หน้าบวม ICP สูง สมองบวม'),
(0,'K1',[24],'หลังผ่าตัด ENE บวก → postoperative chemoradiation cisplatin'),
(0,'K1',[24],'(trick) T1N0 ลิ้นให้ definitive RT เป็นมาตรฐาน → surgery preferred'),
(0,'K2',[24],'(สั้น) ข้อเสียการให้ RT เป็นหลักแทนผ่าตัด → ไม่ได้ pathologic staging'),
(0,'K3',[25],'มะเร็งช่องปากระยะลุกลามเลือดออก ปวด → palliative RT ไม่หวังหายขาด'),
(0,'K3',[25],'(สั้น) แผลเยื่อบุลิ้นระหว่างฉายแสง → radiation mucositis'),
(0,'K4',[25],'หลังฉายแสงกระดูกขากรรไกรโผล่ตาย → osteoradionecrosis'),
(0,'L1',[26],'ยาเคมีหลักที่ให้ร่วมกับ RT → cisplatin concurrent'),
(0,'L1',[26],'(trick) neoadjuvant chemo ลดก้อนก่อนผ่าตัดเป็นมาตรฐาน → ไม่ใช่'),
(0,'L2',[27],'ผู้ป่วยได้ cisplatin หูอื้อ ได้ยินลดลง → ototoxicity'),
(0,'L2',[27],'(สั้น) Cr ขึ้นหลังได้ cisplatin → nephrotoxicity'),
(0,'M1',[28],'ก้อนพื้นปากชิดขากรรไกรไม่กินกระดูก → marginal mandibulectomy'),
(0,'M2',[29,30],'หลัง hemiglossectomy สร้างลิ้นด้วย → free flap จากต้นขา (ALT)'),
(0,'M3',[29,30,31,32],'free flap อยู่รอดได้เพราะ → ต่อ pedicle กับหลอดเลือดที่คอ'),
(0,'M4',[28,33,34],'การเปิดผ่าริมฝีปากล่างกลาง → lip-split approach เข้าถึงช่องปากส่วนหลัง'),
(0,'N1',[35],'มะเร็งริมฝีปากล่าง 1 cm → wedge excision ปิดตรง'),
(0,'N1',[35],'(trick) ริมฝีปากเป็นมะเร็งช่องปากที่พบบ่อยที่สุด → ลิ้นพบบ่อยสุดใน oral cavity'),
(0,'N2',[36],'ก้อนสันเหงือกล่างลามเข้าเบ้าฟัน → โอกาสกินกระดูกสูง'),
(0,'N2',[36],'(สั้น) มะเร็งสันเหงือกพบมากที่ → mandibular body'),
(0,'N3',[37],'ตำแหน่งในช่องปากที่พบมะเร็งบ่อยสุด → oral tongue'),
(0,'N3',[37],'(สั้น) มะเร็งลิ้นมักเกิดที่ → ขอบข้างลิ้นส่วนหลัง'),
(0,'N4',[38],'มะเร็งพื้นปากใกล้กลาง → ต้องดูแลต่อมคอสองข้าง'),
(0,'N4',[38],'ก้อนพื้นปากใต้ลิ้นอุดท่อ → ต่อม submandibular บวม'),
(0,'N5',[39],'ผู้เคี้ยวหมาก ก้อนกระพุ้งแก้มอ้าปากลำบาก → buccal mucosa cancer'),
(0,'N6',[40],'มะเร็ง RMT พยากรณ์ไม่ดีเพราะ → ชิด mandible/pterygoid'),
(0,'N6',[40],'(สั้น) retromolar trigone อยู่ → หลังฟันกรามล่างซี่สุดท้าย'),
(0,'N7',[41],'ก้อนกระดูกแข็งกลางเพดานเรียบ → torus palatinus'),
(0,'N7',[41],'(trick) แผลเพดานแข็งส่วนใหญ่เป็น minor salivary tumor → SCC พบบ่อยสุด'),
(0,'O1',[42],'ปัจจัยพยากรณ์สำคัญสุดต่อการอยู่รอด → neck node involvement'),
(0,'O1',[42],'(สั้น) การป้องกันที่ได้ผลที่สุด → เลิกบุหรี่ เหล้า หมาก'),
]
A=[(i+1,)+a[1:] for i,a in enumerate(A)]
assert len(A)==100,len(A)
random.seed(37)
ans=list('ABCDE')*20; random.shuffle(ans)
qs={}; asked={k:[] for k in P}
for n,pt,pg,ang in A:
    assert set(pg)<=set(P[pt][0]),(n,pt,pg)
    trick=ang.startswith('(trick)')
    qs[str(n)]={'pt':[pt],'pages':pg,'angle':ang.replace('(trick) ','').replace('(สั้น) ',''),'tags':['Head & neck','Plastic','Onco'],'trick':trick,'short':(n%3==0) or ang.startswith('(สั้น)'),'ans':ans[n-1]}
    asked[pt].append(n)
pts={k:{'pages':v[0],'level':v[1],'desc':v[2],'asked':asked[k]} for k,v in P.items()}
bad=[]
for k,v in pts.items():
    c=len(v['asked'])
    if not ((2<=c<=4) if v['level']=='M' else (1<=c<=2)): bad.append((k,c))
EXCL={1:'ปก',43:'Thank You'}
cov=set(p for q in qs.values() for p in q['pages'])
need=set(range(1,44))-set(EXCL)
print('(ก) หน้าที่ไม่มีข้อ',sorted(need-cov)); print('(ข–ง) ประเด็นนอกช่วงรอบ',bad)
assert cov>=need and not bad and not (cov&set(EXCL))
M=sum(v[1]=='M' for v in P.values()); m=len(P)-M
plan={'code':'L37','questions':100,
 'tier_reason':f'{len(need)} หน้าเนื้อหา (ไม่นับปก p1 · Thank You p43 · p2 เคสนำใช้เป็นโจทย์ · p28–34 ภาพผ่าตัด/flap ใช้ตามลายมือ) · ประเด็นต้องรู้ {M} × 2 = {2*M} + รอง {m} = {2*M+m} ≤ 100 → ขั้น 100 ไม่ปัดขึ้น',
 'points':pts,'qs':qs,'excluded_pages':{str(k):v for k,v in EXCL.items()},
 'cautions':['ตอบตาม guideline ปัจจุบัน (NCCN Head and Neck v3.2026 · AJCC 8th ฉบับแก้ มิ.ย. 2018 · EHNS–ESMO–ESTRO 2020 · WHO OPMD 2021 + Iocca 2020 · ADA 2026 · D\'Cruz NEJM 2015 · EORTC 22931/RTOG 9501) แล้วบอกใน opinion ว่าสไลด์/ลายมือหน้าไหนต่าง',
  '✏ ตัด IJV 2 ข้างพร้อมกัน → หน้าบวม/ICP สูง/สมองบวม (ไม่ใช่ stroke) · ✏ circumvallet → circumvallate',
  '! HPV → oropharynx · formaldehyde ↔ nasopharynx · leukoplakia ประเมินซ้ำ ~2 สัปดาห์แล้ว biopsy (ลายมือ F/U 2–3 เดือน) · MT รวม ~9.8% · CXR → CT chest/PET · definitive RT ระยะแรก/preop RT/neoadjuvant chemo ไม่ใช่มาตรฐาน → surgery preferred · immunotherapy = pembrolizumab ไม่ใช่ tumor vaccine · lip most common → AJCC แยก vermilion · ลิ้นพบบ่อยสุด',
  'p14 ลายมือคำย่อ 2 ตัวอ่านไม่ชัด ห้ามใช้ตัดสินคำตอบ']}
json.dump(plan,open('/home/claude/ac-mdcu/parts/PLAN_L37.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
orig={'id':'L37','title':'L37 PLASTIC · Cancer of Oral Cavity','short':'L37','src':'L37 Intraoral cancer (Cancer of Oral Cavity) — Pasu Promniyom, MD (Plastic) · L37_Intraoral_cancer__78_.pdf · 43 หน้า (ไฮไลต์ + ลายมือ) · เบลอตาผู้ป่วย p21 p35 p36 p39','tags':['Head & neck','Plastic','Onco'],
 'head':'/* Unit round — L37 PLASTIC · Cancer of Oral Cavity · term (ผู้ใช้สั่ง 19 ธ.ค. 2026) · 100 ข้อ ตามแผนครอบคลุม parts/PLAN_L37.json (สไลด์ 43 หน้า · เนื้อหา 41 หน้า)\n   เฉลยแบบ 78/Gen Sx ตามต้นแบบ L28/L38/L33.1 · ประกอบด้วย python3 parts/asm_unit.py L37 จาก parts/fill/l37_r*.json (สร้างด้วย parts/l37_common.py) + parts/L37_orig.json (ans/tags จากแผน)\n   case-based · kimg = img/l37_p<N>.jpg · notes = parts/notes_L37_pages.py (ถอดครบทุกหน้า parts/notes_pg/L37/) */',
 'QB':[{'n':int(k),'ans':'ABCDE'.index(v['ans']),'tags':v['tags']} for k,v in sorted(qs.items(),key=lambda x:int(x[0]))]}
json.dump(orig,open('/home/claude/ac-mdcu/parts/L37_orig.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(plan['tier_reason']); print(Counter(ans),'trick',sum(q['trick'] for q in qs.values()),'short',sum(q['short'] for q in qs.values()))
