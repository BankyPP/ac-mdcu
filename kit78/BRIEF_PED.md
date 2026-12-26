# BRIEF เพิ่มเติมสำหรับ Ped (อ่านต่อจาก BRIEF_WRITE.md) — ใช้ตั้งแต่ปี 76
ผู้ใช้สั่ง: "เน้นคุณภาพ คุณภาพดีสุดก่อน แล้วเร็วที่สุดเท่าที่เป็นไปได้" · ผู้สั่งจะตรวจเนื้อหาทุกข้อเองก่อนขึ้นเว็บ
1. อ่าน kit78/BRIEF_WRITE.md, kit78/EXAMPLE_MAIN.json (ตัวอย่างหลัก), kit78/EXAMPLES_APPROVED_23DEC.json (อ่านข้อ Ped ให้ครบ) และตัวอย่างที่อนุมัติล่าสุด parts/explain/data_ped/zq77B2_01.json 3 ข้อแรก
2. เขียนสคริปต์ kit78/src_ped_ob/ped<batch>_01.py, _02 … (4–6 ข้อต่อไฟล์) ด้วย bash heredoc แบบ quoted ('EOF') โครงเดียวกับ ped77b2_01.py: `from _save import save,mkap` · `P[K('เลข')]=dict(...)` · `save(P,'data_ped','zq<BATCH>_01')` แล้วรัน แก้ที่สคริปต์แล้วรันใหม่ ห้ามแก้ JSON ตรง
3. เขียนครบทุกช่องในรอบเดียว ตั้งเป้าให้พอตั้งแต่แรก: interp 130–190 · why 450–590 · wrong 130–220/ช้อย · trap 150–220 · summary 7 bullet รวม 620–800 (bullet ละ ~95) · opinion 150–250 · variants 4 ข้อรวม 330–400 (ข้อละ ~85)
4. ตรวจ: `bash kit78/chk.sh /tmp/all_ped.json parts/explain/data_ped/zq<BATCH>_*.json` จาก root repo → ต้องได้ `OK 0` และ `BOLD OK`
5. ทุกช้อยผิดต้องมี "จะถูกถ้าเป็น…" ผู้ป่วยจริงอีกรายที่ช้อยนั้นถูกต่อคำถามเดียวกัน หรือ "ไม่มีสถานการณ์ใด… เพราะ…" · ห้าม "จะถูกถ้าถาม/คำถาม"
6. why จบด้วย "· ตรงคีย์ในไฟล์ตอบ X …" (หรือ "· คีย์ในไฟล์ตอบ X แต่เว็บตอบ Y เพราะ…" หรือ "· ไฟล์ไม่มีคีย์ …") ยกจาก KEY/GRAY/NOTES เท่านั้น · ห้ามเอ่ยชื่อผู้ทำคีย์ ผู้จด หรือคนไข้
7. อย่าเปลี่ยนโจทย์ ช้อย หรือคำตอบ · opinion ไม่เห็นด้วยกับคำตอบเว็บให้เขียนตรง ๆ แล้วรายงาน · บอกด้วยว่าเว็บเติมข้อมูลอะไรจากต้นฉบับ ถ้ามีผลต่อคำตอบ
8. ข้อที่เรื่องเดียวกับปีอื่น เขียนใหม่ให้เข้ากับโจทย์ข้อนั้น อย่าก๊อป · ค้นเรื่องเดิมได้: grep ใน parts/explain/data_ped/zq7[78]*.json เพื่อให้ตัวเลขตรงกันทั้งเว็บ
9. เช็ค guideline ด้วย WebSearch (mode standard, ไม่เกิน ~10 ครั้งต่อ batch) เฉพาะเรื่องที่เปลี่ยนได้หรือไม่แน่ใจ · ตัวเลขที่ไม่แน่ใจและไม่ได้เช็ค ให้เขียนเป็นหลักการแทน และห้ามอ้างแหล่งหรือปีที่ไม่แน่ใจว่ามีจริง
## ตัวเลขที่ตกลงแล้ว (ใช้ให้ตรงกัน)
- zinc ท้องเสีย 10–14 วัน: WHO 2024 ใช้ 5 mg/วัน (เดิม 20 mg) · ORS some dehydration 75 mL/kg (50–100) ใน 4 ชม.
- เหลือง AAP 2022 · นมแม่ครบกำหนด 14 วัน เส้นส่องไฟราว 21–22 · เหลือง ≥2 สัปดาห์ตรวจ direct bilirubin
- สำลัก AHA/AAP 2025: เด็ก >1 ปี ตบหลัง 5 + กดท้อง 5 · ทารก ตบหลัง 5 + กดอก 5
- UTI AAP 2026 (ต.ค.): US หลัง febrile UTI ครั้งแรก · VCUG เมื่อ US ผิดปกติ/ซ้ำ · รักษาสั้นลง
- IE prophylaxis AHA 2021 · Kawasaki AHA 2024 (IVIG 2 g/kg ภายใน 10 วัน, CAA 25%→4%) · ARF Jones 2015
- HIV ทารก (ไทย): เสี่ยงต่ำ AZT 4 สัปดาห์ · เสี่ยงสูง AZT+3TC+NVP 6 สัปดาห์ (DHHS เสี่ยงต่ำ 2 สัปดาห์) · anti-HIV inconclusive ซ้ำ 2 สัปดาห์
- TB contact <5 ปี: ตัด active TB แล้ว TPT ทันที (3HR/3HP/4R/6–9H) WHO 2024
- CPP Endocrine Society 2026: หญิง <8 ชาย <9 · ไม่ทำ MRI ทุกรายในหญิง >6 ปีที่ไม่มีอาการสมอง · B2 ติดตาม 4–6 เดือนก่อน
- เหล็ก รักษา 3–6 ป้องกัน 1–2 mg/kg/วัน · levothyroxine CH 10–15 mcg/kg/วัน · epinephrine 0.01 mg/kg IM · adenosine 0.1→0.2 mg/kg · furosemide 1 mg/kg
- T1DM/DKA ISPAD 2024, ADA 2026 · asthma GINA 2026 · CAP/พาราพนิวโมนิก IDSA/PIDS 2026 · SSC children 2026 · ITP เด็ก ASH 2019 · แพ้ไข่ฉีด flu ได้ · 6 เดือน–8 ปีครั้งแรก 2 เข็มห่าง ≥4 สัปดาห์
- AR ARIA-EAACI 2024–2025: INAH+INCS > INCS > INAH · constipation: ล้างก้อน PEG 1–1.5 g/kg/วัน 3–6 วัน แล้ว maintenance
- UTI เพาะเชื้อจากสวน ≥10,000 CFU/mL (AAP 2026 เดิม 50,000) · cystitis ≥2 ปี 3–5 วัน · febrile UTI 5–7 วัน
- polycythemia: venous Hct >65% + มีอาการ หรือ >70–75% ไม่มีอาการ → partial exchange ด้วย NSS เป้า 55%
- nebulized epinephrine croup 1:1000 0.5 mL/kg สูงสุด 5 mL · dexamethasone 0.6 mg/kg · octreotide 1–2 mcg/kg แล้ว 1–2 mcg/kg/ชม.
- why ให้ยาว ≥450 ตั้งแต่แรก (รอบ 76 หลายข้อได้แค่ ~435)
