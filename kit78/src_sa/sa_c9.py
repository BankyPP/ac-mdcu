# แก้แหล่งล้าสมัยใน ans/flag/exp/interp/approach ของ MEQ เคส (หลัง c1–c5) · ไม่แตะโจทย์และคีย์ในไฟล์
import json,glob,re,os
from _sv import *
A=json.load(open('/tmp/case.json'));H=os.path.dirname(os.path.abspath(__file__))
done={}
for f in glob.glob(H+'/../../parts/meqaudit/patch_sa_c[1-5]*.json'):
  for k,v in json.load(open(f)).items():done.setdefault(k,set()).update(v)
def co(s):
  s=re.sub(r'CO 764(,? ?\(?)2019',lambda m:'CO 831'+m[1]+'2021',s);return s.replace('CO 764','CO 831')
def put(k,f,v):P.setdefault(k,{})[f]=v
for k,c in A.items():
  for f in('interp','approach'):
    if f not in done.get(k,()) and 'CO 764' in (c[f] or ''):put(k,f,co(c[f]))
  for s in c['subs']:
    for f in('ans','flag','exp'):
      if f not in done.get(s['key'],()) and 'CO 764' in (s.get(f) or ''):put(s['key'],f,co(s[f]))
def rep(key,f,a,b):
  c=key.rsplit('#',1)[0];s=next(x for x in A[c]['subs'] if x['key']==key);t=P.get(key,{}).get(f,s[f]);assert t.count(a)==1,(key,f,t.count(a));put(key,f,t.replace(a,b))
rep('MDCU78|RoD|4#4','ans','ความผิดพลาดของห้องปฏิบัติการ (prozone, technical)','ความผิดพลาดทางเทคนิคของห้องปฏิบัติการ')
rep('MDCU79|RoB|ข้อ 3#5','ans','คุ้มครองสวัสดิภาพ/ อนุญาตสมรสโดยมีเงื่อนไข/ ลงโทษน้อยลง','คุ้มครองสวัสดิภาพแทนการลงโทษ หรือลงโทษน้อยลง')
put('MDCU79|RoB|ข้อ 3#7','flag','⚠ กฎหมายเปลี่ยนแล้ว ควรเช็กสไลด์: True ตรงกับ ป.อ. ม.277 ฉบับปี 2558 · ฉบับที่ 27 พ.ศ. 2562 ตัดเรื่องอนุญาตให้สมรสออก เหลือมาตรการคุ้มครองสวัสดิภาพแทนการลงโทษ ตามกฎหมายปัจจุบันข้อความนี้จึงเป็น False · ไม่มีเฉลยในไฟล์')
rep('MDCU77|RoD|MEQ 2#5','flag','CDC 2021: ceftriaxone + doxycycline + metronidazole สำหรับ outpatient; ถ้า admit อาจใช้','CDC 2021 จัดเป็นสูตรฉีดหลักของผู้ป่วยใน; ทางเลือกคือ')
rep('MDCU77|RoD|MEQ 2#5','flag','⚠ ไม่เห็นด้วยบางจุด: ไฟล์ใช้','⚠ เห็นด้วยกับสูตรในไฟล์:')
save('patch_sa_c9');print({k:list(v) for k,v in P.items()})
