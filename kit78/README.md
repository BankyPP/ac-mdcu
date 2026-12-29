# kit78 — ทำให้ "ทุกวอร์ดที่อัพข้อสอบเก่า" ได้เฉลยระดับ Subspe 78 / Gen Sx อัตโนมัติ (ผู้ใช้สั่ง 28 พ.ย. 2026 12:31)
> 🧑‍⚕️ **29 ธ.ค. 2026: โจทย์ MCQ เป็นเคส ยกเว้นข้อที่ถามเป็นเคสไม่ได้ เช่น Which of the following… (ไม่ต้องแปะเคส) — ทำตาม `kit78/CASE_RULE.md`** (รายละเอียดในไฟล์ครบ ยกเว้นส่วนที่บอกคำตอบ · ไม่เปลี่ยนที่จดมานอกจากผิดแน่ ๆ · ช้อยเหมือนเดิม) แทนกติกาเดิมเรื่องห้ามแก้โจทย์ในไฟล์นี้
> 📏 **29 ธ.ค. 2026: ความยาวใช้ `kit78/LENGTH_RULE.md` เท่านั้น** (interp+why+wrong+trap+summary รวม 2,341–3,052 ตัวอักษร แต่ละช่องเท่าไรก็ได้ · ช่วยจำ ~120 · ความเห็น ~285 · โจทย์แบบใหม่ ~480) — ตัวเลขความยาวรายช่องอื่นในไฟล์นี้ยกเลิกแล้ว อ่านไฟล์นั้นก่อนเขียนข้อแรก
มาตรฐาน: project doc `kit/มาตรฐานเฉลย-แบบ78-GenSx.md` · ด่าน build: `tools/explain_quality.js` (DEPTH78) + `tools/explain_gate.js`

## ⭐ ตัวอย่างหลัก (ผู้ใช้ล็อก 26 ธ.ค. 2026 "ให้นี่เป็นตัวอย่างแบบแน่นอน ผมไม่ต้องมาบอกอีก แต่เรื่อง bold ก็อย่าลืมด้วย")
- `kit78/EXAMPLE_MAIN.json` = Subspe 78 RoB ข้อ 2 เป็นตัวอย่าง**จังหวะประโยค** (ความยาวเปลี่ยนเป็น LENGTH_RULE.md 29 ธ.ค.) (ผู้ใช้แก้ 26 ธ.ค. 13:47: ตัวหนาของข้อนี้ไม่ดี ห้ามยึด → ตัวหนาดู `EXAMPLES_APPROVED_23DEC.json`) · ใช้กับทุกข้อใหม่ ทุกวอร์ด ทุกเว็บ ทั้งข้อสอบเก่าและ Unit
- ด่าน `tools/style_gate.js` (ความยาว + ตัวหนาทุกช่อง) รันเองใน `explain_build.py` และ `build_site.py` → ข้อใหม่ที่ไม่ตรงขึ้นเว็บไม่ได้ · ข้อเก่าก่อน 26 ธ.ค. จำไว้ใน `tools/style_old_29dec.bin` ไม่บล็อก · ห้ามเติมไฟล์นี้หรือปิดด่านเพื่อให้ข้อใหม่ผ่าน

## 🔗 ข้อคล้าย + Parallel Quiz ทุกข้อ ตั้งแต่แรก (ผู้ใช้สั่ง 26 ธ.ค. 2026 · ทวทว)
- ลงข้อสอบเก่าชุดใหม่ (MCQ/MEQ/OSCE) เมื่อไร ต้องเทียบหาข้อคล้ายกับทุกปีในวอร์ดในรอบเดียวกัน แล้วใส่กลุ่มใน `<DIR>/dups.js` (MCQ) หรือ `<DIR>/mdups.js` (MEQ/OSCE) · Parallel Quiz ใช้ได้เองเมื่อมีลิงก์
- ด่าน `tools/similar_gate.js` รันเองใน build_site.py: ข้อใหม่ที่ยังไม่เทียบ = build หยุด · ดูรายการ `--list <DIR>` · เทียบแล้วไม่มีจริง `--none <DIR> "<key>"` (ห้ามใช้ข้ามการเทียบ)

## 🖼 ข้อที่มีรูป: ให้อ่านรูปเอง (ผู้ใช้สั่ง 26 ธ.ค. 2026 · ทวทว ทุกประเภทข้อสอบ ทั้งข้อสอบเก่าและ Unit)
- โจทย์ = เคส + ข้อมูลก่อนการตรวจนั้น แล้วบอกแค่ว่ามีรูปอะไร (เช่น "A CT scan of the brain is shown.") **ห้ามบรรยายสิ่งที่อ่านจากรูปได้** · เก็บไว้เฉพาะสิ่งที่รูปไม่บอกแต่ต้องใช้ตอบ (คลำได้นิ่ม/เจ็บ ขนาด ตำแหน่งนอกรูป ประวัติ)
- คำใต้รูป: `imgNote` = ก่อนตอบ บอกแค่ชนิดภาพ + ที่มา · `imgFull` = คำอ่านรูปเต็ม แสดงแทนหลังเห็นเฉลย (ใส่ในไฟล์ data ตรง ๆ ได้สำหรับข้อใหม่) · ป้ายข้อย่อยก็ห้ามเฉลย
- รูปโจทย์ห้ามมีชื่อโรค/ลายมือเฉลยติดมา → ครอปหรือปิดก่อน (สไลด์เต็มหน้าอยู่ใน kimg)
- คงคำบรรยายไว้เมื่อ: ไม่มีรูป · รูปเบลอ/ไม่เห็นสิ่งนั้น/รูปไม่ตรงข้อสอบจริง · ไฟล์ยืนยันว่าข้อสอบจริงเขียนบรรยายไว้เอง
- แก้ข้อเดิม: เพิ่มใน `parts/imgstem/<dir>.json` (วิธีในหัวไฟล์ `tools/imgstem_build.py`) — ห้ามแก้ต้น stem ใน data ตรง ๆ เพราะเป็นคีย์ความคืบหน้า · โจทย์ที่เห็นบนเว็บของข้อเหล่านี้คือ `new` ในไฟล์นี้ ไม่ใช่ในไฟล์ data

## แหล่งอ้างอิงตามวอร์ด
- **OB-GYN MDCU → `kit78/REFS_OBGYN.md` (บังคับอ่าน)** · วอร์ดอื่น: guideline/textbook ล่าสุด (T) > สไลด์ (L) > resource (R) > โน้ต (N)

## ด่านที่บังคับเอง (ไม่ต้องจำ)
- `python3 tools/explain_build.py <DIR>` ตรวจ**ทุกข้อในแพตช์ `parts/explain/<DIR>/zq*.json` และ `zz*.json`** ด้วย DEPTH78 — ไม่ผ่านแม้ข้อเดียว = build หยุด ห้าม push
  - DEPTH78 (29 ธ.ค.): เหลือแค่กันช่องว่าง + ทุกช้อยผิดมี "จะถูกถ้า/ไม่มีสถานการณ์ใด/ข้อความถูก" + variants 4 ข้อ + mnemonic + guide ไม่ว่าง · ความยาวรวมตรวจที่ style_gate.js · ห้าม "นอกสไลด์" / "จะถูกถ้าคำถาม"
  - ชุดต้นแบบที่ยกเว้น: `parts/explain/<DIR>/_depth_exempt.txt` (Subspe: MDCU78| — ผู้ใช้ห้ามเปลี่ยนรูปแบบ)
- ดังนั้นเฉลยข้อสอบเก่าของวอร์ดใหม่ **ต้องเขียนเป็นแพตช์ zq/zz ใน parts/explain/<DIR>/** (ไม่เขียนลงไฟล์ data ตรง ๆ) — loader (`tools/load.js`, `build_site.py`) โหลด `<DIR>/explain.js` ทุกวอร์ดอยู่แล้ว

## ขั้นตอนเมื่อผู้ใช้อัพข้อสอบเก่าวอร์ดใหม่ / ปีใหม่
1. บอก model + effort (Opus 5.5 High) · อ่าน `kit/มาตรฐานเฉลย-แบบ78-GenSx.md` + kit การลงข้อสอบเก่าของวอร์ดนั้น
2. **ลงโจทย์เป็นเคสตาม `kit78/CASE_RULE.md`** (ข้อมูลในไฟล์ครบ ห้ามเปลี่ยนที่จดมา · คำตอบเว็บ ≠ คีย์ ต้องเขียนในข้อ) และ **notes = ถอดหน้าไฟล์ครบ** ตัวพิมพ์ + ลายมือ + ไฮไลต์ + สไลด์/รูปที่แปะ + "ที่ปรับในเว็บ" · kimg = รูปหน้านั้น · ห้ามชื่อนักศึกษา/ผู้โพสต์/ชื่อผู้ป่วย/HN
   - **ช่อง "สิ่งที่เขียนไว้ในไฟล์" ทำตาม `kit78/BRIEF_NOTES.md` ทุกข้อ (มีด่านใน build · 25 ธ.ค. 2026)**
3. `node kit78/dump.js <DIR> /tmp/all_<DIR>.json` → แบ่ง key เป็น batch ละ 10–12 ข้อ
4. **ตัวอย่างก่อน:** เขียนเอง 1–2 ข้อแรกของปี/วอร์ดใหม่ ทำ PDF (หัวข้อ Kanit · เนื้อหา Sarabun) ส่งผู้ใช้ แล้วทำต่อ (ไม่ต้องรอ เว้นแต่ผู้ใช้ทักว่าไม่ใช่)
5. **subagent ขนาน 5–8 ตัว** (general-purpose · background) แต่ละตัวได้: "อ่าน kit78/BRIEF_WRITE.md แล้วทำตาม · dump /tmp/all_<DIR>.json · key: … · แพตช์ parts/explain/<DIR>/zqNN.json" — ต้องได้ `python3 kit78/gate78.py /tmp/all_<DIR>.json <แพตช์>` OK 0
   - วอร์ดที่มีเฉลยอยู่แล้วแต่บาง → `kit78/BRIEF_DEEPEN.md` แพตช์ `zz*`
   - ตัวหลัก (ไม่ใช่ subagent) เป็นคน build/ship เอง · subagent ห้ามแตะ git
6. `python3 tools/explain_build.py <DIR>` (ด่าน DEPTH78) → `python3 build_site.py` → commit + push → รายงาน **BUILD วันเวลา** ทุกครั้ง
7. ตรวจปิดงาน: `python3 kit78/gate78.py /tmp/all_<DIR>.json parts/explain/<DIR>/z*.json` = OK 0 · บอกผู้ใช้ว่า "งานครบหมดแล้ว" เมื่อครบจริง · อัปเดต project doc สถานะ
## Unit round (โจทย์จาก lecture)
ใช้แบบ Subspe L22/L23: ถอดทุกหน้าสไลด์/ชีทจากรูป (`parts/fill/src_unit/BRIEF_T.md`) → เขียน (`BRIEF_W.md`) → `uchk.py` (เกณฑ์ ≈ p25 ของ L26 ที่ผู้ใช้อนุมัติ) → asm → `tools/unit_full_check.py` ขาด 0

## Short answer (MEQ)
MCQ ใช้ zq* + gate78 · short answer ใช้ `kit78/BRIEF_SA.md` + `dump_sa.js` + `gate_sa.py` → `parts/meqaudit/patch_sa_*.json` → `node parts/meqaudit/build_fixes.js` แล้ว commit `parts/meqaudit` กับ `data_<ward>/meq_fixes.js` เองก่อนรัน ship.sh (ship.sh ไม่ได้ add ให้)
- MEQ แบบเคส: `kit78/BRIEF_CASE.md` + `dump_case.js` + `gate_case.py` (แพตช์ patch_sa_c*)

## 🧾 เฉลยท้ายข้อ MEQ/OSCE ครบทุกวอร์ดแล้ว (26 ธ.ค. 2026)
Subspe 964 · Ped 195 · OB-GYN MDCU 205 · Med MDCU 296 · Med SI 482 · Gyne SI 225 = 2,367 ข้อ · ข้อใหม่ต้องมีครบตั้งแต่แรก: `tools/station_explain_build.py --check` หยุด build ถ้าขาด

## ⤵ ตอบแล้วเลื่อนมาที่ขอบบนกล่องเฉลย (26 ธ.ค. 2026)
ทุก round ใช้ `toExp(selector)` ใน `site/app.js` เท่านั้น ห้ามใช้ scrollIntoView หลังส่งคำตอบ

## 🩹 แก้คำตอบ MEQ/OSCE ข้อเดิม (26 ธ.ค. 2026)
ห้ามแก้ใน data ตรง ๆ → ใส่ `parts/station_fix/<DIR>/fix_NN.json` รูป `{"SET|Ro|ข้อ":{"title","stem","notes","imgAlt","subs":{"1":{"ans","exp","points","kw","crit"}}}}` แล้วรัน `python3 tools/station_explain_build.py <DIR>` · แก้ interp/why/opinion ในแพตช์ `parts/station_explain/` ให้ตรงกัน และย้ายข้อในกลุ่มข้อคล้าย (`mdups.js`) กับ `meq_hy_*.js` ถ้าโรคเปลี่ยน

## 🧑‍⚕️ โจทย์ MEQ/OSCE = เคสจริง + คำถามข้อย่อยเต็ม (26 ธ.ค. 2026 · ทวทว)
- ผู้ใช้สั่ง: ทุกข้อย่อยต้องแยกและเขียนคำถามเต็มแบบข้อสอบจริง (ห้าม "Answer." "Diagnosis." "Report.") · ข้อที่เกี่ยวกับโรคหรือหัตถการต้องเป็นเคสผู้ป่วยเหมือน MCQ (หัตถการเลือก 1–2 indication จริง) · ข้างบนมีเคส + รายการคำถามครบ ข้างล่างประโยคเดียวกัน
- brief `kit78/BRIEF_STEM.md` · ตัวอย่าง `kit78/EXAMPLE_STEM.json` · ดึงข้อ `node tools/station_case_dump.js <DIR> /tmp/sc.json` · ดูข้อ `kit78/pk_case.py` · ด่าน `kit78/gate_case_stem.py`
- **ความยาวเคส ≤ 3 บรรทัดมือถือ (~118 ตัวอักษร · ผู้ใช้สั่ง 28 ธ.ค. 2026):** เคสที่โชว์บนเว็บ = `parts/station_short/<slug>.json` ทับช่อง `c` · ดูข้อ `python3 tools/short_dump.py <slug> a-b` · บันทึก `python3 tools/station_short.py <slug> ไฟล์.txt` (บรรทัด `เลข|ข้อความ`) · ยาวตามไฟล์/แล็บได้ → `--long` · ทุกข้อต้องมี ไม่งั้น build หยุด
- แพตช์ `parts/station_case/<slug>/*.json` → `tools/station_case_build.py` (build_site.py เรียกเอง) → `<dir>/station_case.js` · ใส่จริงหลัง osce2meq ด้วย `tools/station_case.js` → **โจทย์และคำถามบนเว็บ = แพตช์นี้ ไม่ใช่ใน data**
- วอร์ดที่มีโฟลเดอร์แล้ว: ข้อ MEQ/OSCE ใหม่ที่ไม่มีแพตช์ = build หยุด (ครบแล้ว: Subspe Sx 964 · Ped 195 · OB-GYN MDCU 205 · Med MDCU 296 · Med SI 482 · Gyne SI 225 = ครบทุกวอร์ด 2,367)
- เคสทีละ Part: เคสข้างบนไม่ขึ้นรายการคำถามล่วงหน้า · `"info":{"2":…}` แก้ข้อมูลใหม่ของ Part ที่บอกคำตอบ · short answer ของแท็บ MEQ โชว์เคส + รูป + คำถามเต็ม (`q.scv`) · `"="` ใช้เคส/คำถามเดิมที่ผ่านกติกาแล้ว (`kit78/case_keep.py`)
- คำตอบเก่าของข้อที่แยกข้อย่อยเพิ่มย้ายให้เอง (`q.spx`, `mqSpl` ใน site/meq.js) · `_t0.txt` ห้ามเปลี่ยน

## 🅱 แก้ตัวหนาเฉลยเก่าโดยไม่แตะเนื้อหา (ผู้ใช้สั่ง 26 ธ.ค. 2026 · ทวทว เริ่ม Subspe)
- ✅ ครบ: Subspe 1,634 (66–79 · 26 ธ.ค.) · **Med MDCU 1,193** (79–66 + P’Pugun + Prac) · **Med SI 1,441** (SI134–127) เสร็จ 27 ธ.ค. 2026 — `bf.py scan` ไม่ผ่าน 0 ทั้งสามวอร์ด · Ped/OB-GYN/Gyne SI มีครบอยู่แล้ว · Unit Subspe ผู้ใช้สั่งไม่ต้องทำ
- ⏳ เหลือ **Gen Sx (data) 1,628 ข้อ — ต้องถามผู้ใช้ก่อนแตะ**
- วิธี: `node kit78/dump.js <DIR> /tmp/all.json` → `python3 kit78/boldfix/bf.py split /tmp/all.json /tmp/w/<ชุด> 23 <SET>` → subagent ตัวละ 2 ชุด อ่าน `kit78/boldfix/BRIEF_BOLD.md` เขียน spec จน `SPEC OK` → `bash kit78/boldfix/ship.sh <DIR> /tmp/all.json "ข้อความ" <spec …>` (เทียบเนื้อหาก่อน/หลังให้เอง ต่างแม้ตัวเดียว = หยุด)
- จบวอร์ดแล้วรัน `python3 kit78/boldfix/neg.py <dump>` หาตัวหนาที่คำว่า ห้าม/เลี่ยง/ไม่มี หลุดอยู่ข้างนอก (ความหมายกลับ) · เว็บ SI: ship.sh เติม `--inst si` ให้เองแล้ว
- เนื้อหาที่เจอว่าขัดกัน: `kit78/boldfix/FLAGS_subspe.md`, `kit78/boldfix/FLAGS_med.md` (รอผู้ใช้สั่ง)
