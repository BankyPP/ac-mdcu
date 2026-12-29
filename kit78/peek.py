# python3 kit78/peek.py <dump> <slug> <ชุด_NN> "<key>" … → อ่านฉบับรวมเฉพาะช่องที่แตะ (Y · ช้อยผิด · สรุปใหม่ · ความเห็น · ช่วยจำ · โจทย์ใหม่) ใช้สุ่มตรวจก่อน ship
import json,sys
A=json.load(open(sys.argv[1]));P=json.load(open(f'parts/explain/{sys.argv[2]}/zzL_{sys.argv[3]}.json'))
for k in sys.argv[4:]:
  p=P[k];a=A[k];print('\n##',k);print('WHY',p.get('why',a['why']))
  for x,y in p.get('wrong',{}).items():print(' ',x,y)
  print('S+',p.get('summary',[])[len(a['summary']):]);print('O',p.get('opinion','(เดิม)'));print('M',p.get('mnemonic','(เดิม)'));print('V',p.get('variants','(เดิม)'))
