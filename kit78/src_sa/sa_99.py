# แก้คำตอบตัวอย่าง/หมายเหตุของเว็บที่ล้าสมัย (ไม่แตะโจทย์และคีย์ในไฟล์) — รวมทับแพตช์ sa_0N รายช่อง
from _sv import *
import json
A=json.load(open('/tmp/sa.json'))
def f(k,**kw):
  s=A[k]['subs'][0];o={}
  for x,(a,b) in kw.items():
    assert s[x].count(a)==1,(k,x,s[x].count(a));o[x]=s[x].replace(a,b)
  P[s['key']]=o;return o
f('MDCU77|RoD|Recall 5',ans=('Not yet classified (myometrial hypertrophy, AV malformation, chronic endometritis ฯลฯ)','Not otherwise classified (FIGO 2018 · ชื่อเดิมปี 2011 คือ Not yet classified) เช่น myometrial hypertrophy, AV malformation, isthmocele'),rubric=('Not yet classified','Not otherwise / Not yet classified'))
P['MDCU77|RoD|Recall 5#1']['flag']='FIGO 2018 ใช้ N = "Not otherwise classified" และจัด chronic endometritis ไว้ใน E ตรงกับที่ไฟล์เขียน · FIGO 2011 ใช้ "Not yet classified" ให้คะแนนเท่ากันทั้งสองชื่อ (แก้หมายเหตุเดิม 23 ธ.ค. 2026)'
o=f('MDCU77|RoC|3.7',ans=('favorable (induction สำเร็จใกล้เคียง spontaneous labor): ','favorable: ≥ 9 คลอดทางช่องคลอดสำเร็จราว 96% ตาม RTCOG OB 65-028 (2565) · '))
o['flag']='⚠ จุดตัดต่างกันตามแหล่ง: RTCOG 2565 ใช้ ≥ 9 · ตำราไทย ≥ 8 / ≤ 5 · ACOG PB 107 (2009) > 8 / ≤ 6 · ACOG CPG 9 (2025) ไม่กำหนดนิยาม unfavorable ค่าเดียว → ระบุแหล่งที่ใช้ ทุกเกณฑ์ให้คะแนนเท่ากัน · ไม่มีเฉลยในไฟล์ เฉลยโดย Claude'
f('short ans รวม||13',ans=('<b>4</b> probable asphyxia (≥ 32 wk คลอด)','<b>4</b> probable asphyxia (RTCOG 2564: ตรวจซ้ำวันเดียวกัน ยัง ≤ 6 ให้คลอด · ACOG: ≥ 32 wk มักให้คลอดเลย)'))['flag']='⚠ คะแนน 4 แหล่งขัดกัน: ไฟล์ให้ทำซ้ำ · RTCOG OB 64-026 (2564) ตรวจซ้ำวันเดียวกัน ถ้ายัง ≤ 6 ให้คลอด · ACOG PB 229 (2021) มักให้คลอดเลยเมื่อ ≥ 32 สัปดาห์ · คะแนน 6 น้ำคร่ำปกติ: ครบกำหนดคลอด ก่อนกำหนดทำซ้ำใน 24 ชม. ตรงกันทุกแหล่ง'
f('short ans รวม||26@p7',ans=('ACOG PB 200, 2018 / ASRM','ASRM และ ESHRE · ไม่บังคับว่าต้องติดต่อกัน'),rubric=('ACOG PB 200','ASRM / ESHRE'))['flag']='⚠ แหล่งไม่ตรงกัน: ไฟล์แก้จาก Three เป็น Two ตรงกับ ASRM 2026 และ ESHRE 2022 (≥ 2 ครั้ง ไม่บังคับว่าติดกัน) · นิยามดั้งเดิมของ habitual abortion ≥ 3 ครั้งติดต่อกัน ยังรับ'
f('short ans รวม||46',ans=('หรือช่องปากของผู้อื่น</b>','หรือช่องปากของผู้อื่น</b> (นิยามปี 2562 ตามไฟล์) · <b>ฉบับที่ 30 พ.ศ. 2568</b> มีผล 30 ธ.ค. 2568 นับการใช้<b>อวัยวะอื่นหรือวัตถุล่วงล้ำอวัยวะเพศหรือทวารหนัก</b>ด้วย'))['flag']='⚠ กฎหมายเปลี่ยนแล้ว: ไฟล์ใช้นิยามปี 2562 · พ.ร.บ.แก้ไขเพิ่มเติมประมวลกฎหมายอาญา (ฉบับที่ 30) พ.ศ. 2568 มีผลตั้งแต่ 30 ธันวาคม 2568 เพิ่มการใช้อวัยวะอื่นหรือวัตถุ และรวมอวัยวะเพศจากการผ่าตัด · ตอบตามไฟล์ได้คะแนนเต็ม'
save('patch_sa_99')
