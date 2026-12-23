# สถานะแก้เฉลย Ped + OB-GYN ระดับ 78 (ผู้ใช้สั่ง 23 ธ.ค. 2026 12:51 "โอเค เริ่มแก้แค่ ped, obgyn" — Med ยังไม่ต้องทำ)
> 🔀 23 ธ.ค. 13:42 แยก 2 แชท: ไฟล์นี้ = แชท Ped · OB-GYN ใช้ kit78/STATUS_OBGYN.md · ขึ้นเว็บด้วย `bash kit78/ship.sh data_ped "ข้อความ"` เท่านั้น
ต้นแบบที่ผู้ใช้อนุมัติ: kit78/EXAMPLES_APPROVED_23DEC.json · แพตช์: parts/explain/data_ped/zq*.json, parts/explain/data_obgyn/zq*.json
ข้อที่ยังไม่ทำ = ข้อที่ key ไม่อยู่ในแพตช์ zq* (นับ: python3 kit78/left.py data_ped | data_obgyn)
ลำดับ: Ped 78 A→B→D → 77 A→B→D → 76 A→B→D → 75 D → 74 A→B→D → OB-GYN 79 B → 78 B→C→D → YUZU

## ความคืบหน้า (อัปเดต 23 ธ.ค. 2026)
- Ped 78 RoA ครบ 74/74 (zq78A_01–06 + zq00) · ถัดไป Ped 78 RoB ข้อ 1 → RoD แล้วส่ง PDF ตัวอย่างก่อนเริ่มปี 77
- opinion ไม่เห็นด้วยกับคีย์: 78A ข้อ 61 (คีย์ C rub · เว็บ B คอโป่ง) · 78A ข้อ 69 (คีย์ D Chlamydia · เว็บ A pertussis)
- สคริปต์: kit78/src_ped_ob/ped78a_0N.py + _save.py (from _save import save → save(P,'data_ped','zq78B_01')) · ap(n,field,i,text) ใช้เติมความยาวท้าย bullet
- เขียน summary รวม ~600–750 และ variants รวม ~330 ตั้งแต่แรก จะได้ไม่ต้องกลับมาเติม (เกณฑ์ 550/300)
- guideline ที่เช็คแล้ว: SSC Children 2026 · Endocrine Society CPP 2026 · ESPGHAN/NASPGHAN constipation 2026 (ยังเปิดฉบับเต็มไม่ได้) · ISPAD 2024 + ADA 2026 · AAP hyperbilirubinemia 2022 · AHA/AAP PALS+BLS 2025 (สำลักเด็ก = ตบหลัง 5 + กดท้อง 5) · WHO TPT 2024 · แนวทางตรวจ HIV กรมควบคุมโรค 2563 (inconclusive = ซ้ำ 2 สัปดาห์) · AAP GDD/ID genetics 2025 · ATLS 11e ออก 2025 (ยังไม่ได้อ่าน) · ฉันทามติ JMG ยุโรปออก ธ.ค. 2026 (ยังไม่ได้อ่าน)
