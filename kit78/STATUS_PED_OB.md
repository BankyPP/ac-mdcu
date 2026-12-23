# สถานะแก้เฉลย Ped + OB-GYN ระดับ 78 (ผู้ใช้สั่ง 23 ธ.ค. 2026 12:51 "โอเค เริ่มแก้แค่ ped, obgyn" — Med ยังไม่ต้องทำ)
> 🔀 23 ธ.ค. 13:42 แยก 2 แชท: ไฟล์นี้ = แชท Ped · OB-GYN ใช้ kit78/STATUS_OBGYN.md · ขึ้นเว็บด้วย `bash kit78/ship.sh data_ped "ข้อความ"` เท่านั้น
ต้นแบบที่ผู้ใช้อนุมัติ: kit78/EXAMPLES_APPROVED_23DEC.json · แพตช์: parts/explain/data_ped/zq*.json, parts/explain/data_obgyn/zq*.json
ข้อที่ยังไม่ทำ = ข้อที่ key ไม่อยู่ในแพตช์ zq* (นับ: python3 kit78/left.py data_ped | data_obgyn)
ลำดับ: Ped 78 A→B→D → 77 A→B→D → 76 A→B→D → 75 D → 74 A→B→D → OB-GYN 79 B → 78 B→C→D → YUZU

## ความคืบหน้า (อัปเดต 23 ธ.ค. 2026)
- **Ped 73A ครบ 15/15** (zq73A1_01–03 · ไฟล์ไม่มีคีย์) รวม Ped 705 · ถัดไป 73B → 73C → 73D (รายละเอียดไฟล์อยู่ท้าย data_ped/README.md) · มั่นใจแค่ปานกลาง: 3 (NSS กับ PGE1), 11 (น้ำหนักในไฟล์ขัดกัน)
- ✅ **Ped ครบทั้งวอร์ด 690/690** (75D 61 ข้อ zq75D1–D3 · 74 64 ข้อ zq74E1–E3 ใหม่รอบนี้ 125 ข้อ) · ไฟล์ 75D และ 74 ไม่มีคีย์เกือบทั้งหมด (บางข้อผู้จดเขียนคำตอบไว้ ตรงกับเว็บทุกข้อ)
- ✅ 74A 20 ผู้ใช้สั่งเปลี่ยนคำตอบ B → C (18 เดือน) 23 ธ.ค. 17:10 ให้ตรงคีย์ 77D 20.3 และ 78B 49 · แก้ทั้ง data_ped/data_b22.js และ zq74E1_04
- ข้อที่มั่นใจแค่ปานกลาง: 75D 2, 9 (รูปชิดเปลือกตา), 12, 29, 45 · 74A 9, 16, 21, 26 · 74B 32, 74, 78, XX
- ปรับให้ตรงกันทั้งเว็บ: HIV เสี่ยงสูงของไทย = แม่ได้ ART <12 สัปดาห์ (แก้ 78B 5) · MAC prophylaxis DHHS เด็ก ≥6 ปี <200 เมื่อ ART ยังกดไวรัสไม่ได้ เดิม 50 (แก้ 77D 21.7)
- **Ped 76 ครบทั้งปี 124/124** (A 41 · B 75 · D 8 · zq76A1–A2, B1–B4) · รวม Ped 565/690 · ส่ง PDF ตัวอย่างปี 76 แล้ว ผู้ใช้สั่งต่อจนจบ Ped · brief สำหรับผู้ช่วย: kit78/BRIEF_PED.md
- 76 คำตอบเว็บต่างจากคีย์: A 40 (A→B) · D 2 (A→C) · B 16, 17 (A→B) · B 35 (A→B) · B 50 (A→B) · B 53 (C→D) · A 18 (A,B→A) · มั่นใจน้อยสุด B 30 (ไฟล์ไม่มีคีย์ เว็บ A ต่ำ–ปานกลาง) · ไม่มีข้อที่ opinion ไม่เห็นด้วยกับเว็บ
- เกณฑ์เพาะเชื้อ UTI จากสวน AAP 2026 ≥10,000 CFU/mL (จากบทสรุป Epocrates ยังไม่ได้เปิดฉบับเต็ม) แก้ 77A 91, 78B 34 ให้ตรงกันแล้ว
- **Ped 77 ครบทั้งปี 241/241** (A 103 · B 65 · D 73 · zq77A1–A4, B1–B3, D1–D3) · รวม Ped 442/690
- 77 คำตอบเว็บต่างจากคีย์: A 8 (B→A) · 62 (B→A) · 75 (A→C) · 77 (A→B) · 82 (A→B) · 47 (ไม่มีคำตอบ→D) · 79 (เว็บกลับคำถาม) | B 20 (A→B) · 25 (A→B) · 63 (C→B) · 16 (คีย์ว่าง→B) | D 6.1 (C→A) · 7.7 (D>A→B) · 8.2 8.3 (A,B→A) · 12.2 (เว็บกลับคำถาม→D) · 5.1 คีย์ว่าง→E | **D 7.5 คีย์กับเว็บตรงกัน (C) แต่ opinion เอนไป D CDH**
- guideline ที่เช็คเพิ่มรอบ 77: WHO 2024 zinc 5 mg/วัน (เดิม 20 mg) แก้ใน 78B 56, 78D 9 แล้ว · AAP drowning พ.ค. 2026 · AAP UTI 2026 (US ก่อน VCUG) · AAP cCMV ก.ย. 2026 · CDC แพ้ไข่ฉีด flu ได้ · DHHS HIV ทารกเสี่ยงต่ำ AZT 2 สัปดาห์ (ไทย 4) · PALICC-2 2023 · AAD acne 2024 · EV-A71 vaccine มีในไทย 6 เดือน–5 ปี
- **Ped 78 ครบทั้งปี 199/199** (A 74 · B 75 zq78B_01–12 · D 50 zq78D_01–06) · รวม Ped 201/690
- 78 RoD ไฟล์ไม่มีคีย์ทั้งชุด · ไม่มีข้อที่ไม่เห็นด้วยกับคำตอบเว็บ
- opinion ต่างจากคีย์ 78B: ข้อ 4 (คีย์ D NS1 · เว็บ A CBC) · 14 (คีย์ C ATB · เว็บ A decubitus) · 46 (คีย์ D albumin+furosemide · เว็บ C furosemide) · 57 (คีย์ B? X-ray · เว็บ A ENT) · x6 ไฟล์ไม่มีคีย์ ไม่เห็นด้วยเต็มที่กับคำตอบเว็บ B (เอนไป A dextrose) · 17 คีย์ B,D (เว็บปรับช้อย D)
- guideline ที่เช็คเพิ่ม: DHHS perinatal HIV มิ.ย. 2026 (เสี่ยงสูง = ZDV/3TC + NVP หรือ DTG) · CAH Endocrine Society 2018 ยังเป็นฉบับล่าสุด · ASH ITP 2026 ปรับเฉพาะผู้ใหญ่ เด็กใช้ 2019 · IDSA/PIDS CAP 2026 (เฉพาะ parapneumonic effusion) · WHO arboviral 2025 · AHA Kawasaki 2024 · AAP UTI ต.ค. 2026 (ยากิน + สั้นลง ≤7 วัน) · AAP AHT policy 2020 + technical report 2025
- Endocrine Society CPP 2026: ไม่ทำ MRI เป็นประจำในหญิง >6 ปี/ชายโตที่ไม่มีอาการทางสมอง · หญิง B2 ติดตาม 4–6 เดือนก่อนส่ง lab · หยุด GnRHa หญิง 10–11 ชาย 11–12 ปี (แก้ 78B 53, 78D 15 แล้ว) · ARIA-EAACI 2024–2025: INAH+INCS > INCS > INAH · KDIGO NS เด็ก 2025, IgAN/IgAV 2025 · EASL-ERN Wilson 2025
- PDF ตัวอย่าง: kit78/pdf_ac.py (ใช้ได้ทั้ง Ped/OB-GYN)
- เขียนครั้งแรกมักได้ summary ~520 และ variants ~285 → ตั้งใจเขียน bullet ละ ~90 และ variant ละ ~80 ตัวอักษร
- Ped 78 RoA ครบ 74/74 (zq78A_01–06 + zq00) · ถัดไป Ped 78 RoB ข้อ 1 → RoD แล้วส่ง PDF ตัวอย่างก่อนเริ่มปี 77
- opinion ไม่เห็นด้วยกับคีย์: 78A ข้อ 61 (คีย์ C rub · เว็บ B คอโป่ง) · 78A ข้อ 69 (คีย์ D Chlamydia · เว็บ A pertussis)
- สคริปต์: kit78/src_ped_ob/ped78a_0N.py + _save.py (from _save import save → save(P,'data_ped','zq78B_01')) · ap(n,field,i,text) ใช้เติมความยาวท้าย bullet
- เขียน summary รวม ~600–750 และ variants รวม ~330 ตั้งแต่แรก จะได้ไม่ต้องกลับมาเติม (เกณฑ์ 550/300)
- guideline ที่เช็คแล้ว: SSC Children 2026 · Endocrine Society CPP 2026 · ESPGHAN/NASPGHAN constipation 2026 (ยังเปิดฉบับเต็มไม่ได้) · ISPAD 2024 + ADA 2026 · AAP hyperbilirubinemia 2022 · AHA/AAP PALS+BLS 2025 (สำลักเด็ก = ตบหลัง 5 + กดท้อง 5) · WHO TPT 2024 · แนวทางตรวจ HIV กรมควบคุมโรค 2563 (inconclusive = ซ้ำ 2 สัปดาห์) · AAP GDD/ID genetics 2025 · ATLS 11e ออก 2025 (ยังไม่ได้อ่าน) · ฉันทามติ JMG ยุโรปออก ธ.ค. 2026 (ยังไม่ได้อ่าน)
