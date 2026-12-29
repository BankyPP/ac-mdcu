# สถานะแก้ความยาวเฉลยตาม kit78/LENGTH_RULE.md (ผู้ใช้สั่ง 29 ธ.ค. 2026)
ลำดับ: **OB-GYN MDCU → Gyne SI → Ped MDCU** · นับสด: `node tools/style_gate.js --left <DIR>`
ก่อนเริ่ม 29 ธ.ค. (MCQ ข้อสอบเก่า · รวม 5 ช่องต่ำกว่า 2,341): OB-GYN 1,090/1,091 · Gyne SI 2,091/2,140 · Ped 1,940/1,968 · ไม่มีข้อเกิน 3,052
MEQ/OSCE (กล่องสรุปข้อ) ต่ำกว่าทั้งหมดเช่นกัน: OB-GYN 205/205 · Gyne SI 224/225 · Ped 195/195 → ทำหลัง MCQ ของวอร์ดนั้น · Subspe Sx MEQ 763 + OSCE 201 สั้นทั้งหมด (เฉลี่ย ~1,990) **ไม่ต้องแก้ สอบไปแล้ว (ผู้ใช้สั่ง 29 ธ.ค.)** · Med MDCU 296 และ Med SI 482 สั้นทั้งหมดเช่นกัน ยังไม่ได้สั่งแก้
## วิธีที่ประหยัดสุด (เก็บข้อความเดิม เติมเฉพาะความรู้ที่ขาด)
1. `node kit78/dump.js <DIR> /tmp/all.json` → `python3 kit78/show.py /tmp/all.json <key …>` (ครั้งละ 4 ข้อ บอกว่าขาดกี่ตัว)
2. เขียน `kit78/src_len/<ชุด>_NN.py` (ดูตัวอย่าง 79B_01.py) → `kit78/addk.py` → แพตช์ `parts/explain/<slug>/zzL_<ชุด>_NN.json`
3. `python3 kit78/gate78.py /tmp/all.json <แพตช์> -v` = OK 0 → สุ่มอ่าน ≥10% → `bash kit78/ship.sh <DIR> "ข้อความ"`
## ความคืบหน้า
- OB-GYN 79B: ทำแล้ว 24/54 (ANC 1–5 · Labor 1 · Preterm 1 · Postterm 1 · Fetal surveillance 1–2 · Puerperium 1–4 · First half bleeding 1–2 · Second half bleeding 1–3 · Hypertensive 1, 2, 2b, 3 · Medical disease 1)
- **ถัดไป:** 79B Multifetal 1 → จบ 79B → 78B → 78C → 78D → 77A–C → 76B–C → YUZU แล้ว Gyne SI แล้ว Ped
