# BRIEF — สรุป High-yield (Phase 2) วอร์ด Gyne SI (`si/data_obgyn`)
อ่าน `parts/SUMMARY_HY_BRIEF.md` (โครงไฟล์ + กติกา ใช้ทั้งหมด ยกเว้นหัวข้อ OB-GYN reference order ซึ่งเป็นของ MDCU) และดูตัวอย่างจริงหนึ่งไฟล์ `data/sum_mcq_stomach-duodenum.js` (Gen Sx = สไตล์ที่ผู้ใช้ชอบที่สุด ดูการจัดกลุ่ม ความแน่น น้ำเสียง)
แหล่งอ้างอิง SI: `parts/sigyne/REF_GYNE.md` (RTCOG + สไลด์ศิริราช → ACOG/ESHRE/ASCCP/CDC/FIGO → Berek & Novak 17e, Williams Gynecology 4e) · ห้ามบอกว่า RTCOG พูดอะไรที่ไม่มีในไฟล์นั้น · ข้อมูลหลักมาจากเฉลยในคลัง (ตรวจแล้ว)
## MCQ
- ดูข้อ: `python3 parts/sigyne/y6/hydump.py "<tag>" > /tmp/hy_<slug>.txt` แล้วอ่านให้ครบทุกกลุ่มด้วย Read เป็นช่วง (ยุบข้อเหมือนกันไว้ให้แล้ว) · สคริปต์ใช้ `sys.path.insert(0,"parts/sigyne/y6"); from hylib import groups,out` แล้ว GR=groups("<tag>") ได้ {เลขกลุ่ม: keys} ตรงกับ hydump อยากได้เฉลยเต็มของข้อใด: `python3 kit78/pk.py /tmp/all_gy.json "<key>"`
- เขียน `si/data_obgyn/sum_mcq_<slug>.js` · เพราะ key เยอะ ให้สร้างไฟล์ด้วยสคริปต์ python: เนื้อหาเขียนเอง ส่วน members อ้างเลขกลุ่มจาก hydump (`G(1,5,12)` → ขยายเป็น key ทุกข้อของกลุ่ม) สคริปต์เก็บที่ `parts/sigyne/y6/src/hy_<slug>.py` เขียนออกเป็น JS ด้วย json.dumps (SUMM.push(…);)
- จัด groups ตามเรื่องทางคลินิก 3–9 กลุ่ม · 1 section = 1 เรื่องที่ถูกถาม · เรียงกลุ่ม/section ตามจำนวน rotation มาก → น้อย · ทุกข้อต้องอยู่อย่างน้อย 1 section
- asked = รูปแบบคำถามที่เคยออกจริง (ไทยปนอังกฤษ) · pattern = 4–9 bullet แน่น มีตัวเลข/เกณฑ์/ขนาดยา/first line ที่ใช้ตอบทุกข้อใน section นั้นได้ · pearls = กับดักและจุดที่คีย์รุ่นพี่ขัดกันหรือแนวทางเปลี่ยน (เขียนชื่อ guideline + ปี) · trend สั้น ๆ
- โจทย์เดียวกันที่คลังตอบต่างกันคนละปี (เพราะช้อยต่างกัน) ให้บอกใน pearls ว่าเลือกอย่างไร
## MEQ (tag gyn / onco / repro)
- ไฟล์แยกตามแบบ: style:"case" → `sum_meq_case_<tag>.js` · style:"seq" → `sum_meq_seq_<tag>.js` (Long answer) · ดูข้อ `node tools/sumdump.js si/data_obgyn MEQ "<tag>" --style case` / `--style seq`
- case ต้องมี flow และ kw ทุก section · seq ใส่ kw ทุก section เช่นกัน
## ตรวจ
`node tools/sumcheck.js si/data_obgyn MCQ "<tag>"` (หรือ MEQ) → `bad 0` · ห้ามเขียน "ข้อ"+ตัวเลข · ห้ามชื่อคน
ห้ามแตะ git / build / ไฟล์อื่น · ห้าม spawn agent · ไฟล์ชั่วคราวใน /tmp ใช้ชื่อขึ้นต้น hy_<slug>
รายงาน ≤8 บรรทัด: ต่อแท็ก กลุ่ม/section/จำนวนข้อ + ผลตรวจ · ข้อที่ดูติดแท็กผิด (key + แท็กที่ควรเป็น) · คำตอบในคลังที่ขัดกันเองหรือน่าสงสัย (key + เหตุผล)
