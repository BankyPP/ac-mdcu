# BRIEF — โจทย์ Quiz ของ CTA OB-GYN MDCU (แท็บที่ 5) · ผู้ใช้สั่ง 2 ม.ค. 2027
อ่านก่อน: `kit78/LENGTH_RULE.md` · `kit78/REFS_OBGYN.md` · `kit78/src_r02u/BRIEF_U.md` (หัวข้อ "เขียนข้อ") · ตัวอย่างที่ขึ้นเว็บแล้ว `kit78/src_cta/obcta12_a.py` ถึง `_i.py`
## เตรียม
1. อ่าน Project doc `obgyn/cta/OB-GYN-CTA-MDCU.procs.json` แล้ว copy ไฟล์ local ไปที่ `/home/claude/cta.json` (lib ใช้ตรวจคำที่ยกมา · ห้าม commit ไฟล์นี้ เพราะ CTA เป็นของเฉพาะบัญชี)
2. แผน `parts/cta_quiz/plan/<id>.json` = แตกทุกบรรทัดเป็นประเด็น รวมลายมือ (`hw`) และทุกหัตถการย่อย · `parts` = หัตถการย่อย (ขึ้นเป็นตัวกรองในแท็บ) แล้วใส่ `pt='<key>'` ในแต่ละข้อ
3. จำนวนข้อ = ทุกประเด็นถูกถามตรง ≥ 1 + เกินไฟล์ 10–15% (`out='…'`) + ข้อหลอก 10–20% แล้วปัดขึ้นให้หาร 50 ลงตัว
## เขียน
- `B(n,[ประเด็น],[tag],stem,[5 ช้อย],ans,[(แถว,'คำในไฟล์คำต่อคำ')],pt=…,out=…)` แล้ว `E(interp…)` · รัน `cd kit78/src_cta && python3 -B <ไฟล์>.py` → OK 0 + BOLD OK
- **ความยาว:** รอบแรกมักสั้นไปราว 400 ตัวอักษร → ตั้งเป้า why 950–1,050 · wrong ช้อยละ 190–210 · trap 240 · summary 7 bullet รวม 550 · interp 170 · variants ข้อละ 90+ · opinion 210+ · mnemonic 65+ · ยังขาดใช้ `u.A(n,why=…,wrong={…},sum=[…],trap=…)` เติมความรู้ ไม่ใช่เติมคำ
- **ช้อยถูกห้ามยาวสุดบ่อย:** ทั้งชุดควรยาวสุดไม่เกินราว 1 ใน 4 (รอบ Leopold แรกได้ 24/50 ต้องแก้) · กระจาย A–E เท่า ๆ กัน
- โจทย์คละความยาว มีแบบ ≤ 25–28 คำบ้าง · เลี่ยงคำกริยา slide (ตัวตรวจนึกว่าอ้างสไลด์)
- ไฟล์ขัด RTCOG/ACOG/Williams → เขียนทั้งสองแบบใน opinion/summary · ไม่มี kimg เพราะไม่มี PDF ต้นฉบับ ถ้าผู้ใช้แนบมาให้ครอปใส่
## ขึ้นเว็บ
`python3 parts/asm_cta.py` (ขึ้นเฉพาะ CTA ที่ครบ) → อ่านเฉลยจริง ≥ 10% → commit ต้นฉบับ → `git fetch` + rebase → `python3 build_site.py` → เปิดทดสอบ → commit docs → push → `gh run list -R BankyPP/ac-mdcu -L 3` · push ต้นฉบับทุก ~20 ข้อ กันงานหาย
