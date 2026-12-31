# tails.py PED66A_01 … → ท้ายช่องความเห็นและช่วยจำหลังเติม (| = จุดต่อ) ใช้ตรวจว่าประโยคต่อกันได้ความ
import json,sys
A=json.load(open('/home/claude/ped.json'))
for f in sys.argv[1:]:
  P=json.load(open(f'/home/claude/ac-mdcu/parts/explain/data_ped/zzL_{f}.json'))
  for k,q in P.items():
    if 'opinion' in q:
      a=A[k]['opinion'];b=q['opinion'];i=0
      while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
      print(k.split('|')[-1],'…'+b[max(0,i-75):i]+'|'+b[i:])
