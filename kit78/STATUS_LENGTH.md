# สถานะแก้ความยาวเฉลยตาม kit78/LENGTH_RULE.md (ผู้ใช้สั่ง 29 ธ.ค. 2026)
ลำดับ (29 ธ.ค. 09:26): **MCQ OB-GYN → MCQ Gyne SI → MEQ/OSCE OB-GYN → MEQ/OSCE Gyne SI → Ped ทั้งหมด → Unit NL ข้อที่ไม่เข้ากฎ** · นับสด: `node tools/style_gate.js --left <DIR>`
ก่อนเริ่ม 29 ธ.ค. (MCQ ข้อสอบเก่า · รวม 5 ช่องต่ำกว่า 2,341): OB-GYN 1,090/1,091 · Gyne SI 2,091/2,140 · Ped 1,940/1,968 · ไม่มีข้อเกิน 3,052
MEQ/OSCE (กล่องสรุปข้อ) ต่ำกว่าทั้งหมดเช่นกัน: OB-GYN 205/205 · Gyne SI 224/225 · Ped 195/195 · Subspe Sx MEQ 763 + OSCE 201 สั้นทั้งหมด (เฉลี่ย ~1,990) **ไม่ต้องแก้ สอบไปแล้ว (ผู้ใช้สั่ง 29 ธ.ค.)** · Med MDCU 296 และ Med SI 482 สั้นทั้งหมดเช่นกัน ยังไม่ได้สั่งแก้
## วิธีที่ประหยัดสุด (เก็บข้อความเดิม เติมเฉพาะความรู้ที่ขาด)
1. `node kit78/dump.js <DIR> /tmp/all.json` → `python3 kit78/show.py /tmp/all.json <key …>` (ครั้งละ 4 ข้อ บอกว่าขาดกี่ตัว)
   · อ่านแบบย่อประหยัดกว่า: `python3 kit78/showc.py /tmp/all.json "MDCU78|RoB|" 0 8` · อ่านฉบับรวมก่อน ship: `kit78/readm.py`
2. เขียน `kit78/src_len/<ชุด>_NN.py` (ดูตัวอย่าง 79B_01.py) → `kit78/addk.py` → แพตช์ `parts/explain/<slug>/zzL_<ชุด>_NN.json`
3. `python3 kit78/gate78.py /tmp/all.json <แพตช์> -v` = OK 0 → สุ่มอ่าน ≥10% → `bash kit78/ship.sh <DIR> "ข้อความ"`
· ความเห็น/ช่วยจำ/โจทย์ใหม่ที่สั้น ให้เติมข้อมูลที่มีประโยชน์จริง (≥18 ตัวอักษร) ห้ามเติมคำลอย ๆ เช่น "ในข้อนี้" ให้ครบเลข · รันเร็ว: `bash kit78/runl.sh /tmp/all.json <slug> <ชุด_NN> -v`
· ก่อน ship ทุกชุด: `python3 kit78/dupadd.py /tmp/all.json <ชุด_NN …>` หาข้อความที่เติมแล้วซ้ำกับเฉลยเดิม (โดยเฉพาะส่วน "จะถูกถ้า…") → เปลี่ยนเป็นความรู้ใหม่
## ความคืบหน้า
- OB-GYN 79B: **ครบ 54/54** (zzL_79B_01–04)
- OB-GYN 78B: **ครบ 80/80** (zzL_78B_01–04)
- OB-GYN 78C: **ครบ 117/117** (zzL_78C_01–06)
- **ถัดไป:** 78D → 77A–C → 76B–C → YUZU แล้ว Gyne SI แล้ว Ped
