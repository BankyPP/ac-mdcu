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

## SI128, 129, 131, 132, 133 (ลง 23 ธ.ค. 2026) — คลังรวม 957 ข้อ
- **SI133** 210 ข้อ: Ro401 30 · Ro402 34 · Ro403 14 · Ro404 21 · Ro405 1 · Ro406 32 · Ro407 45 · Ro408 33
- **SI132** 189 ข้อ: Ro401 14 · Ro402 21 · Ro403 18 · Ro404 33 · Ro405 1 · Ro406 32 · Ro407 41 · Ro408 29
- **SI131** 118 ข้อ: Ro405–406 14 · Ro409–410 19 · Ro411–412 34 · Ro413–414 20 · Ro415–416 31
- **SI129** 115 ข้อ: Ro401–402 27 · Ro409–410 22 · Ro411–412 25 · Ro415–416 41
- **SI128** 164 ข้อ: Ro401–402 18 · Ro403–404 19 · Ro405–406 30 · Ro407–408 27 · Ro409–410 2 · Ro411–412 41 · Ro413–414 3 · Ro415–416 24
- ไฟล์ข้อมูล `data_b8–b40.js` สร้างจาก `parts/sigyne/y5/gen5.py` (อย่าแก้มือ) · คำตอบ/ถ้อยคำที่ต่างจากไฟล์รวมอยู่ใน `ov133.py` · แท็กแก้ใน `tag_*.json` → `tagfix.json`
- เฉลย `parts/explain/si_data_obgyn/zqY*.json` · กติกาเขียน `parts/sigyne/y5/BRIEF5.md` (MEQ: `BRIEF_MEQ5.md`)
- SI133: ถ้อยคำยึดไฟล์แยก rotate · SI128–132 ยึดไฟล์รวมแยกบท (ข้อซ้ำใน rotate เดียวกันที่ไฟล์รวมไว้เป็นข้อเดียว orig มีหลายเลข)
- กฎข้อซ้ำ: ตัดเฉพาะข้อที่ซ้ำกันแน่ ๆ ข้ามไฟล์ในปีและ rotate เดียวกัน (Project doc `kit/กติกาการรวมคีย์หลายปี.md`)
- ชื่อคนในรูปไฟล์แยก rotate ปิดด้วย `parts/sigyne/y5/redact.py`

## SI124–127, SI134 (ลง 24 ธ.ค. 2026) — คลังรวม 2,140 ข้อ
- **SI134** 212 ข้อ (Ro401–404, 408; Ro405–407 ไฟล์ว่าง) · **SI127** 267 · **SI126** 285 (Pool 124–126 ที่ไม่รู้ rotate = `RoX` 46 ข้อ) · **SI125** 264 · **SI124** 155
- `data_b41–b75.js` สร้างจาก `parts/sigyne/y6/gen6.py` (อย่าแก้มือ) · โจทย์/คำตอบ/ข้อที่ปรับของ SI134 อยู่ใน `s134.py` · เฉลย `zqZ*.json` · กติกา `BRIEF6.md`
- MEQ/SEQ SI134 20 ข้อ 59 ข้อย่อย = `meq_b2.js` จาก `meqbuild6.py`
- รูปหน้าไฟล์ Gyne บนเว็บเป็น WebP q55 (build_site.py) เพราะเว็บรวม MDCU+SI ~968 MB ใกล้เพดาน GitHub Pages 1 GB

## MEQ (`meq_b1.js`) — แบ่ง 3 แบบด้วย `sty` + `meqStyles` ใน `si/config.json`
Case (MEQ) = `case` · Long answer (SEQ) = `seq` · Short answer (Formative) = `form` (ไฟล์ชื่อขึ้นต้น Form)
- SI133: Case 7 · SEQ 19 (65 ข้อย่อย) · Ro405 ไม่มี · สร้างจาก `parts/sigyne/y5/meq_*.json` → `meqbuild.py`
- **Short answer (Formative) 179 ข้อ 391 ข้อย่อย (ลง 24 ธ.ค. 2026)** = `meq_b3.js` สร้างจาก `parts/sigyne/form/build.py` (อย่าแก้มือ): ต้นแบบเฉลย 68 ชิ้น `m_*.json` + ไฟล์แยก rotate `sep.py` → แจกทุกรอบที่ออก · เกณฑ์ `chk.py` · รูป `imgs.py` (คนในรูปถ่ายปิดเทา)
  - ปี/Ro (ผู้ใช้สั่ง 24 ธ.ค.): ไฟล์แยก Form_402/403/404/408 = SI134 · ไฟล์รวมใช้ปีที่ไฟล์บอก (SI130 411–412 · SI131 407–408, 411–412 · SI132 402, 407 · SI133 401, 403, 407) · ไม่บอกรุ่น = ปี "Form" (404, 405, 406, 409, 413–414 ก, 413–414 ข) · ไม่รู้ Ro = XX, YY, ZZ, AA… (ยังไม่ได้ใช้) · ซ้ำข้ามรอบลงทุกรอบ
  - ไฟล์รวมบอก OG441 = ชุดเดียวกับ 403 จึงไม่ลงแยก (เนื้อหาตรงกับไฟล์ Form_404) · Ro406 ในไฟล์รวมมีแค่ 9 ข้อ
  - High-yield แยกแท็บของตัวเอง `sum_meq_form_{gyn,onco,repro}.js` จาก `parts/sigyne/form/src/hy_form.py` (ไม่ปนกับ Case/SEQ)

## Reference (ผู้ใช้เลือก 21 ธ.ค. 2026)
1) RTCOG + สไลด์ศิริราช → 2) ACOG / ESHRE / ASCCP / CDC / FIGO → 3) Berek & Novak 17e (2025), Williams Gynecology 4e (2020) · โจทย์ที่ระบุชื่อ guideline ใช้อันนั้น · ข้อคาบเกี่ยว OB (ectopic ฯลฯ) ลงทุกข้อ

## อื่น ๆ
- **สรุป High-yield (Phase 2) ครบ 24 ธ.ค. 2026**: `sum_mcq_*.js` 17 เรื่อง + `sum_meq_case_*` / `sum_meq_seq_*` · สคริปต์ `parts/sigyne/y6/src/hy_*.py` (ห้ามรันซ้ำโดยไม่เช็ก เพราะแก้แท็กหลังสร้าง) · brief `parts/sigyne/y6/BRIEF_HY.md` · ลงข้อเพิ่มแล้วต้องเพิ่ม key ใน section และรัน `node tools/sumcheck.js si/data_obgyn MCQ`
- ตั้งค่าใน `si/config.json`: `scope` เฉพาะ Gyne, `meqTopics` 3 หมวด (gyn, onco, repro), `mornMEQ` · จำนวนข้อ/เวลาสอบจริงยังไม่ใส่
- CTA การตรวจภายใน และการทำ Pap Smear: ผู้ใช้สั่งเปิดให้ทุกคน 23 ธ.ค. 2026 → `CTA_DEF` ใน `site/teach_data.js` (id `siobcta01`) · สำเนา Project doc `obgyn/cta/OB-GYN-CTA-SI.procs.json` · CTA ที่ส่งใหม่ขึ้นให้ทุกคนตั้งแต่แรก
