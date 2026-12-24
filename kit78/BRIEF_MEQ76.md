# ลง MEQ OB-GYN ปี 76 (โจทย์ + เฉลยเต็มพร้อมกัน)
อ่าน: `kit78/REFS_OBGYN.md` · `kit78/BRIEF_CASE.md` (ระดับเฉลยเคส) · `kit78/BRIEF_SA.md` (ระดับเฉลย short answer) · **โครงไฟล์ข้อมูล = `data_obgyn/meq_b7.js` (77B: มีทั้ง case และ sa, ลายมือในคีย์)** ทำช่องให้ครบเหมือนกันทุกช่อง (set ro file kfile sec page page2 orig title tags stem gray interp approach[เคส] trap summary opinion mnemonic variants notes parts[{info,igray,img,subs[{gray,tags,q,marks,ctx,qx,rubric,key,kimg,ans,exp,points,kw,flag}]}]) — title ห้ามบอกคำตอบถ้าเป็นไปได้ให้ใช้อาการ
- เขียนไฟล์ `data_obgyn/meq_b<N>.js` ตามที่สั่ง ห่อ `(function(){ … QB.push(…) })();` · เคสหลายตอนที่ให้ข้อมูลเพิ่มทีละตอน = แต่ละตอนเป็น part (info = ข้อมูลใหม่ที่เปิดเพิ่ม) · เวลา/คะแนนในไฟล์ใส่ใน gray และ marks ตามสัดส่วน
- tags ใช้ id เดิม: ante labor pp comp med gyn onco repro
- ตัวหนาเป็นวลีในทุกช่อง **รวม interp และ approach** · key = ถอดคีย์/ลายมือในไฟล์ (อ่านไม่ออกบอกว่าอ่านไม่ออก) · kimg = ตัดรูปหน้าคีย์ช่วงนั้นด้วย `crop()` ใน `kit78/src_ob7677/lib.py` (from lib import crop) ชื่อ `kmq76b_…`/`kmq76c_…` แล้วเปิดดูว่าไม่ขาด
- คำตอบ (ans) = ถูกที่สุดตาม RTCOG/ACOG/Williams ปัจจุบัน ต่างจากคีย์ให้บอกใน opinion ด้วยคำว่า "คีย์" · ค้นเคส/ข้อเดิมที่เป็นเรื่องเดียวกันใน /tmp/case.json, /tmp/sa.json ให้คำตอบสอดคล้องกัน
- points/kw: ทุก point มี regex ไทย+อังกฤษที่จับคำตอบจริงได้ (คำตอบใน ans ต้องผ่าน regex ทุกข้อ) · points จำนวนเท่ากับ kw
- ความยาว: interp 120–220 · exp ≥380 ต่อข้อย่อย · trap 150–300 · summary 6–7 bullet รวม 600–900 · opinion 150–350 · variants 4 ข้อ มี → รวม 320–480
- ห้าม: ถ้าโจทย์ ผู้ป่วยรายนี้ นอกสไลด์ "ข้อ"+ตัวเลขในเฉลย ชื่อคน (ผู้จด ผู้เฉลย) · `<` `>` เขียน &lt; &gt; · ห้ามแตะ git, build, config, ไฟล์คนอื่น · ห้ามเรียกผู้ช่วยต่อ · WebSearch ≤6
ตรวจ: `node parts/check_meq.js data_obgyn/meq_b<N>.js` ต้อง bad 0 · `node --check` ไฟล์ · โหลดไฟล์ใน node (QB=[]) แล้วเขียนสคริปต์สั้นใน /tmp ตรวจ: ทุกช่องครบ ความยาวตามข้างบน ทุกช่อง/bullet มี <b> regex ทุกตัวคอมไพล์ได้และจับ ans ได้ points.length==kw.length รูป kimg/img มีไฟล์จริง ไม่มีคำต้องห้าม
รายงานสั้น: จำนวนเคส/ข้อ · จุดที่ต่างจากคีย์ · จุดไม่มั่นใจ · รูปที่ขาด
