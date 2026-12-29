# ใช้ในไฟล์ src_len ใหม่: from lenfill import save; save(K,P[,F])  → รวม P กับ F (ส่วนที่เติมรอบสอง · ค่าใน F ทับช่องเดิม, v/w รวมทีละข้อ) ตัดค่าว่าง แล้วเขียน /tmp/add.json
import json
def save(K,P,F={}):
  for k,a in F.items():
    for c,x in a.items():
      if isinstance(x,dict):P[k].setdefault(c,{}).update(x)
      else:P[k][c]=x
  for a in P.values():
    for c in ('v','w','sa'):
      if c in a:
        a[c]={i:t for i,t in a[c].items() if t}
        if not a[c]:del a[c]
  json.dump({K+k:a for k,a in P.items()},open('/tmp/add.json','w'),ensure_ascii=False)
