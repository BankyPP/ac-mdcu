import sys; sys.path.insert(0,'/tmp/shipw/kit78'); from rt import *; load('/tmp/all_ob_new.json')
def b(k,s,cut=' · คีย์'):
  w=A[k]['why'];i=w.rfind(cut);assert i>0,k
  P.setdefault(k,{})['why']=w[:i]+' '+s+w[i:]
IOL='RTCOG OB 65-028: การชักนำการคลอด (2565)';FM='RTCOG OB 63-025: การเฝ้าระวังทารกในครรภ์ระยะคลอด (2563)'
g('YUZU||2.10',FM);b('YUZU||2.10','<b>RTCOG OB 63-025</b> ให้หยุดยาเร่งคลอดและแก้ในครรภ์ก่อนเช่นกัน')
r('YUZU||2.10','opinion','ช้อย B ก็ไม่แนะนำเป็นประจำแล้วใน ACOG CPG 10 (2025)','ช้อย B สองแหล่ง<b>ขัดกัน</b> RTCOG 2563 ยังให้ แต่ ACOG CPG 10 (2025) ไม่ให้เป็นประจำ')
g('YUZU||15.2',FM);b('YUZU||15.2','<b>RTCOG OB 63-025</b> ใช้เกณฑ์ &gt;5 ครั้งใน 10 นาทีเหมือนกัน')
g('YUZU||19.12','RTCOG OB 66-030: การตรวจคลื่นเสียงความถี่สูงทางสูติกรรม (2566)');b('YUZU||19.12','<b>RTCOG OB 66-030</b> ใช้ระยะ 2 cm ในไตรมาส 3 เช่นกัน')
g('YUZU||21.1','RTCOG OB 68-039: ภาวะโลหิตจางในสตรีตั้งครรภ์ (2568)');r('YUZU||21.1','opinion','ตรง ACOG PB 233','ตรง RTCOG OB 68-039, ACOG PB 233')
g('YUZU||21.5','RTCOG OB 68-039: ภาวะโลหิตจางในสตรีตั้งครรภ์ (2568)');b('YUZU||21.5','<b>RTCOG OB 68-039</b> ให้เสริมธาตุเหล็ก 30–60 mg ต่อวัน')
g('YUZU||14.4','RTCOG OB 67-035: เจ็บครรภ์คลอดและถุงน้ำคร่ำรั่วก่อนกำหนด (2567)');r('YUZU||14.4','opinion','ตรง ACOG PB 217','ตรง RTCOG OB 67-035 และ ACOG PB 217')
g('MDCU78|RoC|ANC 4','RTCOG OB 66-029: การดูแลสตรีตั้งครรภ์ (2566)');r('MDCU78|RoC|ANC 4','opinion','ตรงกับ ACOG PB 187','ตรงกับ RTCOG OB 66-029, ACOG PB 187')
g('YUZU||17.3','RTCOG OB 66-030: การตรวจคลื่นเสียงความถี่สูงทางสูติกรรม (2566)');b('YUZU||17.3','<b>RTCOG OB 66-030</b> ใช้ AC หรือ EFW ต่ำกว่า percentile 10 เหมือนกัน')
g('YUZU||26.1',IOL);g('MDCU78|RoC|Infection 2',IOL)
r('YUZU||26.1','why','จึงให้<b>ผ่าคลอดทันที</b>','จึงให้<b>ผ่าคลอดทันที</b> RTCOG OB 65-028 ก็จัดเริมระยะมีรอยโรคเป็นข้อห้ามชักนำคลอด')
for k in ('MDCU78|RoB|อื่นๆ 13',):
  r(k,'guide','ACOG Practice Bulletin No. 142: Cerclage for the Management of Cervical Insufficiency (2014)','ACOG Clinical Practice Guideline No. 12: Obstetric Cerclage (2026 · แทน PB 142 ปี 2014)')
r('MDCU78|RoB|อื่นๆ 13','why','ACOG PB 142 ให้ทำ','ACOG PB 142 เดิมให้ทำ')
r('MDCU78|RoB|อื่นๆ 13','opinion','ACOG PB 142 ระบุ 13–14 สัปดาห์ ส่วนตำราทั่วไปเขียน 12–14 จึงเข้ากับช้อยเดียว','ACOG PB 142 เดิมระบุ 13–14 สัปดาห์ (CPG 12 ปี 2026 แทนแล้ว อ่านได้แค่บทคัดย่อ) เข้ากับช้อยเดียว')
save('data_obgyn','zqZ_00')
