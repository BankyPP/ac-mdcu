# สถานะแก้เฉลย OB-GYN ระดับ 78 (แยกจาก Ped 23 ธ.ค. 2026 13:42 เพื่อทำ 2 แชทพร้อมกัน)
แชท OB-GYN แก้ไฟล์นี้ไฟล์เดียว · แชท Ped แก้ STATUS_PED_OB.md ไฟล์เดียว · ขึ้นเว็บด้วย `bash kit78/ship.sh data_obgyn "ข้อความ"` เท่านั้น
ลำดับ: 79 B → 78 B→C→D → YUZU · สคริปต์ kit78/src_ped_ob/ob79b_NN.py · แพตช์ parts/explain/data_obgyn/zq79B_NN.json
## 🆕🆕 ข้อสอบเก่า 79 + 75 (1 ม.ค. 2027) — ลงครบทุกไฟล์ที่ผู้ใช้ส่ง 20 ไฟล์
- ใหม่: MCQ 176 (79C 46 · 79D 56 · 75B 43 · 75D 31) · MEQ 16 เคส + Recall 20 (79C 4 · 79D 4 · 75B 4+10 · 75D 4+10) · OSCE 41 สถานี (79B 7 · 79C 7 · 79D 7 · 75B 10 · 75D 10) · short ans รวม K2–K75 21 ข้อ (หัวข้อจากคีย์ลายมือ 75B ที่คลังยังไม่มี)
- มีอยู่แล้วไม่ลงซ้ำ: MCQ 79B + คีย์, MEQ 79B (ไฟล์ Key 79B MEQ ว่าง) · ไฟล์ "เฉลย AC MEQ สู 75 rotate B by MDCU76 rotate C" ที่จริงเป็นเฉลย MEQ **76 RoB** → ใส่เป็นคีย์ไฟล์ที่ 2 (M76BK2) 14 ข้อ · คีย์ลายมือ 75B หน้า 1–5 ใส่เพิ่มใน short ans รวม 46 ข้อ (ksa75_*)
- วิธี: `kit78/src_ob7579/*.py` (lib.py MCQ · mlib.py MEQ/OSCE) → `parts/ob7579/` → `mkdups.py` → `node parts/asm_ob7579.js` (data_b7, meq_b18–22, osce_b4–8) · แก้ข้อไหนให้แก้ใน .py แล้วรัน .py + asm + build ใหม่ (mkdups อ่าน /tmp/dups ไม่ต้องรันซ้ำ ใช้ parts/dups_ob7579.json ที่มี)
- ข้ามแถวเดียว: 79D Gyn Anatomy 2 (ไฟล์จดแค่ "เด็ก") · หัวข้อ 8 Placental insufficiency ในคีย์ 75B (ไฟล์เว้นคำตอบว่าง)
- **ยังขาด:** 79A ทั้งหมด · 78A MCQ/MEQ + 78 OSCE ทุก Ro · 77D MCQ + 77 OSCE ทุก Ro · 76A ทั้งหมด + 76D MCQ/MEQ · 75A, 75C ทั้งหมด · 74 ลงไปทุก Ro · ไม่มีคีย์: MCQ 79D 75B 77A 78D · MEQ 79B 79C 79D 75D 77A 77C 78B–D · High-yield ยังไม่ได้นับชุด 79/75 (รอผู้ใช้สั่ง)
## 🆕 ข้อสอบเก่า 76–77 (เริ่ม 23 ธ.ค. 2026 22:37) — ลงโจทย์ใหม่ + เฉลยเต็มพร้อมกัน
- ไฟล์ที่ส่ง 21 ไฟล์: **MEQ 77A–D + Key 77B, 77D ขึ้นเว็บแล้วตั้งแต่ 18 ต.ค. ไม่ต้องลงซ้ำ** · งานใหม่: MCQ 77A (84 ข้อ ไม่มีคีย์), 77B+Key, 77C+Key, 76B+Key, 76C+Key · MEQ 76B+Key, 76C+Key · OSCE 76B (ท้ายไฟล์ MCQ), 76C, 76D
- วิธี: `kit78/src_ob7677/<ชุด>_NN.py` (lib.py: B = โจทย์, E = เฉลย) → `node parts/asm_ob7677.js` (data_b6.js + topics/tags/dups จาก parts/dups_ob7677.json) → chk.sh → commit ไฟล์ข้อมูลเอง → ship.sh · code ไฟล์เพิ่มใน config.json
- เพดานขั้นต่ำที่ติดบ่อย: summary ≥550 (7 bullet ละ ~80), variants ≥300 · ความยาวตามหัวข้อ 🎯 ใน BRIEF_WRITE.md
- **ทำแล้ว:** 77A ข้อ 1–12 · **ต่อไป:** 77A ข้อ 13–84 → 77B → 77C → 76B → 76C → MEQ 76 → OSCE 76
- **High-yield (ผู้ใช้สั่ง 24 ธ.ค. 2026):** ทำทันทีเมื่อลงข้อสอบ 76–77 ครบทุกชุด ไม่ต้องรอสั่งอีก · จัดกลุ่มแบบ Gen Sx นับข้อสอบเก่าครบ
  - **MEQ แยก 2 tab (สั่ง 08:19):** (1) **Case** = สรุปเป็นโรค ๆ ว่าออกโรคอะไรได้บ้าง ถามอะไร ตอบอะไร คล้าย HY เดิมแต่ต้องเห็น**ภาพรวมทุกโรค** (ผู้ใช้คาดว่า 30 กว่าโรค อาจส่งเพิ่มอีก) · (2) **Short answer** = แบบเดิม หรือแบบที่เหมาะ
- ไม่มั่นใจเต็ม/ให้เช็คสไลด์: 77A 5 (ตัวเลขช้อย A, B เติมเอง) · 6 (ช่องทางไม่ระบุ) · 11 (I&D หรือ marsupialization) · 3, 4 (เติมสถานะตั้งครรภ์)
## ความคืบหน้า (อัปเดต 23 ธ.ค. 2026 17:06)
- 79B 54/54 · 78 RoB 80 · RoC 117 · RoD 76 ครบ · ผู้ใช้ดู PDF ปี 78 แล้วสั่งทำต่อ
- **YUZU ครบ 412 ข้อ** (zqYZ_01a, 01–17 = 411 + zq00 1) · **รวม OB-GYN 739/739 ครบทุกปี**
- zq00_approved.json = 3 ข้อที่อนุมัติแล้ว (78C ANC 7 · 79B Puerperium 1 · YUZU 10.12)
- วิธีที่ใช้ได้เร็ว: แชทหลักเขียน 6 ข้อแรก → fork 2 ชุด + แชทหลักเขียนชุดที่ 3 พร้อมกัน (~5–6 นาที/16 ข้อ) → แชทหลักอ่านตรวจทุกชุด
## รอบ RTCOG (23 ธ.ค. 2026 เย็น · ผู้ใช้สั่งยึด RTCOG)
- แพตช์ zqZ_00–06 (สคริปต์ obrt_0–6.py → ต้องรัน `kit78/rt_fix.py` ต่อเสมอ) แก้ 259 ข้อ · อ้าง RTCOG 226 ข้อ (เดิม 0) · ข้อที่ไม่มี RTCOG/ACOG/Williams เหลือ 105 (เดิม 170) เพราะเป็น anatomy, สถิติ, HIV/STI ของ CDC, GTD ฯลฯ หรือ CPG ที่ยังเปิดไม่ได้
- ไม่ได้เปลี่ยนคำตอบข้อใด · ข้อที่ RTCOG กระทบคำตอบ ให้ผู้ใช้เช็กสไลด์: 78B 32 (NDDG = ปกติ แต่ RTCOG = GDM · โจทย์ระบุ NDDG) · YUZU 42.7 (RTCOG ทำ McRoberts + suprapubic พร้อมกัน คีย์ B จึงมีเหตุผล) · YUZU 20.1 (แผนภูมิ RTCOG 2563 หนุนผ่าคลอดเมื่อปากมดลูกไม่พร้อม = ช้อย B) · 78C Hypertensive 1 (B หรือ C) · 35.6, 35.14 (RTCOG ยอมรับมากกว่า 1 ช้อย) · 35.13 (ACOG 2025 ให้เสนอทางลดปวด)
- รอ PDF จากผู้ใช้: OB 69-046, 68-041, 68-040, 69-044, GY 68-038, 68-037, 69-040, 63-015, 64-017, 64-018
- % รกเกาะลึก (OB 67-037) อ่านผ่านตัวสรุป ยังไม่ยืนยันว่านับ "เคยผ่า" หรือ "ผ่าครั้งนี้"
## MEQ short answer 103 ข้อ (ผู้ใช้สั่ง "แก้ข้อสั้นต่อ" 23 ธ.ค. 2026) — ครบ
- แพตช์ parts/meqaudit/patch_sa_00–05*.json (ต้นฉบับ kit78/src_sa) + patch_sa_99 แก้คำตอบตัวอย่างของเว็บ 5 ข้อที่ล้าสมัย · รวมด้วย `node parts/meqaudit/build_fixes.js` · ด่าน `kit78/gate_sa.py` · brief `kit78/BRIEF_SA.md`
- เพิ่มกับดัก สรุป ความเห็น ช่วยจำ โจทย์ต่อยอด 4 ข้อ และคำอธิบายทุกข้อ · โจทย์และคีย์ในไฟล์ไม่แตะ
- แก้คำตอบตัวอย่าง: 77D Recall 5 (N = Not otherwise classified) · 77C 3.7 (เพิ่ม ≥ 9 RTCOG) · รวม 13 (BPP 4) · รวม 26 habitual abortion · รวม 46 (กฎหมายฉบับที่ 30 มีผล 30 ธ.ค. 2568)
- ไม่เห็นด้วยกับไฟล์: รวม 5, 25 (acyclovir = B), 27, 28, 38, 47 (C3 มั่นใจกลาง), 48 (albumin, A/G ลด), 77B 3.1, 3.4 (FGR/oliguria), 77D Recall 7–8
## MEQ แบบเคส 45 เคส (176 ข้อย่อย) — ครบ 23 ธ.ค. 2026
- แพตช์ parts/meqaudit/patch_sa_c1–c5*.json + patch_sa_c9 (แหล่งล้าสมัย CO 764 → CO 831 และ ans 2 ข้อย่อย) · `kit78/BRIEF_CASE.md` · `dump_case.js` · `gate_case.py`
- เติมโจทย์ต่อยอด 4 ข้อและช่วยจำทุกเคส เขียนกับดัก สรุป ความเห็นใหม่ เทียบ RTCOG · แก้ exp ที่สั้น/ผิด/ล้าสมัย 53 ข้อย่อย
- 79B MEQ 3.7 (ศาลอนุญาตให้สมรส) เปลี่ยน True → False ตาม ม.277 ฉบับ พ.ศ. 2562 (ผู้ใช้อนุมัติ 23 ธ.ค. 2026) แพตช์ patch_sa_c91
- ไฟล์ผิด: dexamethasone q6h (ไฟล์ดำ 2, 6, 7) · azithromycin 1 g x 7 วัน (1) · C/S เพราะ cervix ไม่พร้อม (8) · คู่นอน chancroid 60 วัน และ IE prophylaxis ทุกราย (9) · 77B MEQ 2 ไม่ให้ steroid · 77D MEQ 1 aspirin ถึง 28 สัปดาห์
## คำตอบเว็บต่างจากคีย์ (79B)
- Fetal surveillance 2: คีย์ A cord compression · เว็บ B uteroplacental insufficiency (คีย์ผิด)
- อื่น ๆ 3: คีย์ D 90% · เว็บ A 33% (คำนวณได้ 45/140 = 32%)
- Gyn Sexual problems 1: คีย์ F ไม่มีช้อยนี้ · เว็บ E Excitement
- Second half bleeding 1: ไฟล์ Key เขียน "3." แต่โจทย์จดช้อยเดียว เทียบไม่ได้ · เว็บ C abruption
- มั่นใจไม่เต็ม (คำตอบขึ้นกับข้อความที่เว็บเติม): Puerperium 2 · Hypertensive 3 (ต้องส่ง UPCR) · อื่น ๆ 9 (initial vs definitive) · อื่น ๆ 11 · Gyn Ovarian neoplasm 1 (UPT ลบ เติมเอง) · GTD 1
## คำตอบเว็บต่างจากคีย์ (78B)
- 23: คีย์ E 48 ชม. · เว็บ D 24 ชม. (โจทย์เดิมกำกวม) · 30: คีย์ C ฉีดวัคซีน rubella หลังคลอด · เว็บ E ให้คำปรึกษา/เสนอยุติครรภ์ (ช้อย E เว็บเติมเอง ถ้ามีแค่ A–D ข้อที่ไม่อันตรายคือ C)
- คีย์ลังเลเอง: 4 "C/D?" เว็บ D · 9 "B/C?" เว็บ C · 16 "C/E?" เว็บ C · 22 "A+E" รวมเป็น A
- มั่นใจไม่เต็ม: 5 · 8 · 29 · 32 · 39 (stem เว็บปรับ) · 47 · 51 (ACOG 2026 หนุน HT) · 62 · อื่นๆ 3 · อื่นๆ 9 · อื่นๆ 12
## คำตอบเว็บต่างจากคีย์/ผู้จด (78C · 78D)
- C Puerperium 3: คีย์แถว B forceps · เว็บ A shoulder dystocia (คีย์บทนี้เลื่อน 1 แถว ข้อ 4–9 อ่านแบบเลื่อนแล้วตรง) · C Gyn อื่น ๆ 1: ผู้จด ดู-ฟัง-คลำ-เคาะ (B) · เว็บ A ดู-ฟัง-เคาะ-คลำ (Bates)
- D Gyn Dysmenorrhea 2: คีย์ AI B 24–48 ชม. · เว็บ C 48–72 (ถามเพดาน) · D Postterm 1: คีย์ AI เอน PGE2 · เว็บ A PGE1 · คีย์ AI บอกไม่มีช้อยถูก/ช้อยไม่ครบ: D Labor 3 (เว็บ A) · D Preterm 1 (A เว็บเติม) · D Second half bleeding 2 (D เว็บเติม) · D Cervical screening 1 (D เว็บเติม) · D Ovarian neoplasm 1 (คีย์ไม่เห็นรูป เว็บ A จากรูป)
- คีย์ของ 78D ทั้งชุดเป็นเฉลย AI ท้ายไฟล์ ไม่ใช่คีย์อาจารย์
- มั่นใจไม่เต็ม: C Sexual assault 3 (ต่ำ–ปานกลาง ถ้าภาคใช้ Groth ตอบ A anger → ให้ผู้ใช้เช็คสไลด์) · C Hypertensive 1 · C อื่น ๆ 5 · C Labor 5 · C Amenorrhea 1–3 · C POP 2–3 · C Infertility 1–3 · C First half bleeding 6–8 · D GTD 1–2 · D Sexual assault 3 · D Infertility 2 · D Gyn อื่น ๆ 3
## คำตอบเว็บต่างจากคีย์/ผู้จด (YUZU)
- 3.1 คีย์ D arrest (Friedman 2 ชม.) · เว็บ E (ACOG 4 ชม.) · 8.2 คีย์วง C · เว็บ D · 9.1 คีย์วง A observe · เว็บ B DMPA (มั่นใจต่ำ) → ให้ผู้ใช้เช็คสไลด์
- สองเวอร์ชันขัดกัน: 3.5 (B/A → A) · 3.7 (A/D → D) · 3.14 (D/C → D) · 3.16 (D/C → D มั่นใจต่ำ) · 4.3 (D/D+E → D) · 4.5 (B–C/E → E) · 7.7 (D/B+D → D) · 8.5 (A/C → C) · 9.10 (C/B → B) · 10.1 (A/B → B)
- 25.1 คีย์ B Emergency C/S (วงทั้งสองเวอร์ชัน) · เว็บ D ลดไข้แล้วประเมินซ้ำ (CPG 10 · โจทย์ไม่บอก variability)
- 37.1 คีย์ A fractional curettage (ทั้งสองเวอร์ชัน) · เว็บ B เฝ้าดู (ไม่มีเลือดออก เยื่อบุ 6 mm · CO 734/SOGC 451) ควรเช็คสไลด์
- 42.7 คีย์ B suprapubic pressure (ทั้งสองเวอร์ชัน) · เว็บ A McRoberts (PB 178) ควรเช็คสไลด์
- 37.6 คีย์ B fractional curettage (ทั้งสองเวอร์ชัน) · เว็บ E endometrial sampling (ACOG 2018 · เม.ย. 2026)
- 19.13 คีย์ C 3–4 นาที · เว็บ B 30–120 วินาที (สำรอง O2 ในรก · ตรงกับ 78C Labor 11)
- ขัดกันเพิ่ม: 35.1 (A/C → C) · 35.6 (ลังเล B/C → C) · 36.3 (C/E → E) · 39.15 (A/B → B มั่นใจต่ำ ควรเช็คสไลด์) · 40.3 (D/B → B) · 40.7 (B/D → D) · 41.1 (A/B → B) · 42.3 (A/B → A) · 28.2 (A–C/B → C มั่นใจต่ำ ควรเช็คสไลด์) · 29.9 (C/B → C) · 38.3 (B?/A → A) · 38.5 (C=D/C → C) · 39.1 (A/C → A) · 39.4 (?/C → C มั่นใจต่ำ · ร้ายสุดคือ E) · 39.10 (B+C ทั้งคู่ → C ไม่มีขนาดก้อน) · 44.4 (A/E → E) · 45.3 (C/B → B) · 45.5 (B/A → B มั่นใจต่ำ) · 45.7 (C/B → B) · 23.1 (A/ABE → A) · 25.2 (A+E → A) · 27.2 (B/A → A) · 27.4 (A/A+B → A ควรเช็คสไลด์) · 30.6 (A/B → B) · 31.6 (C/A → A) · 46.8 (E/D → D ควรเช็คสไลด์) · 47.2 (E/B+E → E ควรเช็คสไลด์) · 1.20 (B/E → B มั่นใจต่ำ) · 17.7 (B/E → B) · 18.1 (B?/C → C) · 20.1 (C/B+C → C) · 20.7 (วง C+E ทั้งคู่ → C มั่นใจต่ำ)
- ไม่มีช้อย/คีย์ในหนังสือ เว็บแต่งช้อย: 22.1–22.10 และ ปก.1–8 (แต่งโจทย์จากลายมือ) · 26.3 · 31.2 · 31.5 (เติมช้อย) · 5.11 · 12.5 (มีแค่ A) · 13.4 · 13.5
- มั่นใจไม่เต็ม: 34.7 (sitz bath ก็มีเหตุผล) · 35.3 (CIN 2/3 ถูกทั้งคู่) · 36.4 · 29.3 (LFT · ไม่มีช้อยจำเป็นตาม US SPR ควรเช็คสไลด์) · 45.6 (ทุกช้อยเป็นความเสี่ยงจริง ควรเช็คเฉลยอาจารย์) · 44.3 (copper IUD ก็ MEC 1) · 43.6 · 39.6 · 37.9 · 32.3 (ต่ำ–ปานกลาง · POI 2024 หนุน B ไข่บริจาค) · 22.5 · 26.2 · 30.8 · 31.5 · 31.7 · 34.2 · 47.4 · 1.11 · 1.12 · 1.16 · 2.6 · 15.4 · 16.1 · 18.8 · 19.4 · 19.5 · 19.11 · 20.6 (nifedipine ก็ first-line) · 21.6 · 3.2 · 3.10 · 4.2 · 5.8 · 9.3 · 10.3 · 10.10 · 10.14 · 12.2 · 12.9 · 12.12 · 12.13 (ถ้าเป็น septic abortion จริงต้อง E)
## guideline ที่เช็คแล้ว (23 ธ.ค. 2026)
- ACOG CPG 8 labor 2024 (prolonged second stage = เบ่ง >3 ชม. ครรภ์แรก / >2 ชม. ครรภ์หลัง ไม่แยก epidural) · CPG 9 cervical ripening 2025 (misoprostol 25 µg ทุก 3–6 ชม.) · CPG 10 intrapartum FHR ต.ค. 2025 (แทน PB 106 · ไม่ให้ O2 เป็นประจำ) · CPG 11 Diagnosis of Endometriosis ก.พ. 2026 (ฉบับการรักษายังไม่ออก)
- ACOG Committee Statement 26 Maternal Immunizations 2026 (flu ทุกไตรมาส · Tdap 27–36 · RSV 32–36+6) · ACOG cervical screening เม.ย. 2026 (30–65 ปี HPV ทุก 5 ปีเป็นหลัก) · ASCCP 2019 ยังใช้อยู่ · ACOG RhIG <12 สัปดาห์ งดได้ (2024) · ACOG CC5 EIN 2023
- ยังเป็นฉบับปัจจุบัน: PB 222 preeclampsia · PB 226 aneuploidy · PB 227 FGR · PB 231 multifetal · PB 146 postterm · CO 713 steroid · CO 518 IPV + USPSTF IPV 2025 · SMFM #37 vasa previa (reaffirmed 2024)
- WHO/FIGO/ICM PPH ต.ค. 2025 (300 mL + vital signs ผิดปกติ · ATB prophylaxis เมื่อล้วงรก) · CDC STI 2021 ยังใช้อยู่ · DHHS perinatal HIV มี.ค. 2026 · FIGO GTD 2025 + EOTTD/ESGO 2025 · AUA Vasectomy 2026 (ตรวจน้ำอสุจิได้ตั้งแต่ 8 สัปดาห์ · RNMS ≤100,000/mL)
- ยังไม่ได้อ่าน: Williams 27e (ห้ามอ้างตัวเลข) · แนวทาง HIV ไทยฉบับใหม่ปี 2568 (พบแค่ถูกอ้างถึง ยังไม่เจอต้นฉบับ) · RTCOG เปิดได้แล้ว ดู kit78/REFS_OBGYN.md
- เพิ่มรอบ 78B: ACOG menopause ต.ค. 2026 (HT สำหรับ VMS) + FDA ถอด boxed warning พ.ย. 2025 · ESC CVD & pregnancy 2025 (บทคัดย่อ) · ACOG BV partner therapy ต.ค. 2025 (เฉพาะเป็นซ้ำ) · SMFM #70 short cervix 2024 (≤20 mm progesterone · 21–25 พิจารณา) · SMFM #72 TTTS 2024 · IUGA OASI 2026 · RCOG GTG 69 2024 · Endocrine Society DM & pregnancy 2025 · US MEC 2024 (DVT เสี่ยงซ้ำ: CHC 4 · DMPA 3 · LNG-IUD/implant/POP 2 · Cu 1) · AUA stone 2026 · PB 178/189/190/192/193 ยังใช้อยู่ (critical titer 1:16 · Kell 1:4)
- เพิ่มรอบ 78C/D: ACOG Clinical Consensus 4 UTI 2023 (ASB 5–7 วัน · pyelo รับไว้ รวม 14 วัน) · ACOG CPU IAI ก.ค. 2024 · ASRM RPL 2026 (≥2 ครั้ง) · ESGO–ESTRO–ESP endometrial 2025 · US SPR 2024 (ลืมยาคุม · EC มีแค่ Cu-IUD) · SMFM #52 FGR · DHHS prepregnancy HIV · IOM 2009 ยังใช้อยู่ · fFN เลิกผลิต (NHS England)
- PB 226 ถูกแทนด้วย **ACOG Practice Advisory: Screening for Fetal Chromosomal Abnormalities (ม.ค. 2026)** (ยืนยันจากพอดแคสต์สรุป ยังไม่ได้เปิดต้นฉบับ) · CPG 11 (ก.พ. 2026) ครอบเฉพาะการวินิจฉัย endometriosis ยังไม่พบว่าแทน CO 760 · MgSO4 >9/>12/>30 mg/dL ตรงแหล่งอ้างอิง
- ไทย PMTCT 2017 และ HIV 2021/2022 (ผ่านบทความสรุป) · CPG 8 ผ่านสรุป AAFP 2025
- รอบ YUZU: ATA 2026 thyroid in pregnancy · ACOG CPU 2024 GDM screening (ก่อน 24 สัปดาห์ไม่หา GDM เป็นประจำ) · ISUOG single fetal demise · SMFM #46 · Keag 2018 (ครรภ์หลังผ่าคลอด)
- เพิ่ม: ACOG CPG vasomotor/menopause 15 ต.ค. 2026 (ยืนยันจากข่าว) · ATA 2026 ไม่ใช้ anti-TPO ตัดสินการให้ LT4 · TOPF CPG 2021 (DXA)
- แก้เว้นวรรคไทย-อังกฤษที่หลุดใน zq78/zq79 รวม 14 จุด
- เพิ่ม: ACOG postmenopausal bleeding เม.ย. 2026 (TVS + sampling ทั้งคู่ · อ่านจากบทความสรุป) · JAMA Surgery ต.ค. 2026 BRCA1 55% / BRCA2 24% (มะเร็งรังไข่) · Nexplanon 5 ปี (FDA ม.ค. 2026) · SOGC 461 (2025) · US MEC 2024 โรคตับ
- ACOG CPU เม.ย. 2026 (เลือดออกหลังหมดประจำเดือน = TVS + ชิ้นเนื้อในคนส่วนใหญ่) แก้ย้อนใน 78C Endometrium 1 · 78D Menopause 4 · 79B Endometrial cancer 1 · YUZU 35.12, 37.1 แล้ว
- EOTTD/ESGO GTD 2025 · FIGO GTD 2025 · CDC STI 2021 (หูด · HIV)

## เสร็จ 24 ธ.ค. 2026 (ปี 76–77 ครบทั้ง 21 ไฟล์ + High-yield)
- MCQ 77A 84 · 77B 90 · 77C 79 · 76B 65 · 76C 34 = 352 ข้อ · MEQ 76B/76C 8 เคส + 20 recall · OSCE 76B/C/D 29 สถานี (เปิดแท็บ OSCE ใหม่) · เติมตัวหนา interp/approach เคสเดิม 45 เคส (`kit78/boldcase.py`)
- High-yield: MCQ 38 หัวข้อเติมปี 76–77 (`BRIEF_HY_OB.md`, `hydump2.js`) · MEQ แท็บ Case = รายโรค 36 โรค ไฟล์ `sum_meq_case_dz-*.js` (dz:1, ov:{ask,ans} · `BRIEF_HY_CASE_DZ.md`) + ภาพรวมทุกโรค (hysum.js) · แท็บ Short answer 8 หัวข้อ · OSCE 8 หัวข้อ (`BRIEF_HY_OB_OSCE.md`)
- มีไฟล์ใหม่: เพิ่มข้อ → sumcheck จะบอกข้อที่ยังไม่อยู่ในโรคไหน → เติม section เดิมหรือโรคใหม่
