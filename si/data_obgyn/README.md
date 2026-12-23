# Gynecology Y4 (SI) — ข้อสอบ

**วอร์ดนี้คือ Gyne อย่างเดียว ไม่มี OB** (ผู้ใช้แก้ 21 ธ.ค. 2026) · id ยังเป็น `obgyn` และโฟลเดอร์ `data_obgyn` เพื่อไม่ให้ CTA / เกรด / วันสอบในบัญชีผู้ใช้หาย — ห้ามเปลี่ยน id

## ข้อสอบเก่า (MCQ)
| ชุด | ไฟล์ | ข้อ |
|---|---|---|
| SI130 Ro403–404 | `data_b1.js` | 1 |
| SI130 Ro405–406 | `data_b2.js` | 15 |
| SI130 Ro407–408 | `data_b3.js` | 29 |
| SI130 Ro409–410 | `data_b4.js` | 15 |
| SI130 Ro411–412 | `data_b5.js` | 26 |
| SI130 Ro413–414 | `data_b6.js` | 39 |
| SI130 Ro415–416 | `data_b7.js` | 36 |

รวม 161 ข้อ (ลง 21 ธ.ค. 2026) จาก `OG441_M22 รวมข้อสอบเก่าแยกบท (Summative SI130)` โค้ดไฟล์ `GYN130` — ไฟล์พิมพ์ทั้งหมด ไม่มีลายมือ มี MCQ อย่างเดียว ไม่มี MEQ/OSCE
- ไฟล์มี 160 ข้อ · imperforate hymen (เลขรวม 23) ออกทั้ง 405–406 #8 และ 407–408 #24 จึงลงสองชุด
- `orig` = เลข # ของ rotate · ข้อที่ออกซ้ำใน rotate เดียวกัน ไฟล์รวมเป็นข้อเดียว → orig มีสองเลข เช่น `"7, 16"`
- ช้อยส่วนใหญ่ผู้ทำไฟล์เติม/เรียงใหม่ → ตัวอักษร "รุ่นพี่ตอบ X" ในบันทึกอ้างลำดับเดิม ห้ามเทียบตรง ๆ
- ตัดคำใบ้ในวงเล็บออกจากโจทย์/ช้อย 13 ข้อ (บันทึกท้าย notes "ที่ปรับในเว็บ")
- รูป: `gq130_*` = โจทย์ · `gk130_*` = เฉลยในไฟล์ (`si/img/`)
- เฉลยระดับ 78: `parts/explain/si_data_obgyn/zq00–08.json` → `python3 tools/explain_build.py si_data_obgyn` → `explain.js`
- เครื่องมือ/กติกา: `parts/sigyne/` (`REF_GYNE.md` แหล่งอ้างอิงที่ตรวจแล้ว · `BRIEF.md` · `chk.py` · `parse.py`/`items.py`/`gen.py` แกะไฟล์ · `keymap.json` key → เลขข้อรวม)
- Tag: `tags.js` + `TAGS_VOCAB.md` (17 เรื่อง)

## Reference (ผู้ใช้เลือก 21 ธ.ค. 2026)
1) RTCOG + สไลด์ศิริราช → 2) ACOG / ESHRE / ASCCP / CDC / FIGO → 3) Berek & Novak 17e (2025), Williams Gynecology 4e (2020) · โจทย์ที่ระบุชื่อ guideline ใช้อันนั้น · ข้อคาบเกี่ยว OB (ectopic ฯลฯ) ลงทุกข้อ

## อื่น ๆ
- ยังไม่ทำสรุป High-yield จนกว่าผู้ใช้สั่ง
- ตั้งค่าใน `si/config.json`: `scope` เฉพาะ Gyne, `meqTopics` 3 หมวด (gyn, onco, repro), `mornMEQ` · จำนวนข้อ/เวลาสอบจริงยังไม่ใส่
- CTA การตรวจภายใน และการทำ Pap Smear: ผู้ใช้สั่งเปิดให้ทุกคน 23 ธ.ค. 2026 → `CTA_DEF` ใน `site/teach_data.js` (id `siobcta01`) · สำเนา Project doc `obgyn/cta/OB-GYN-CTA-SI.procs.json` · CTA ที่ส่งใหม่ขึ้นให้ทุกคนตั้งแต่แรก
