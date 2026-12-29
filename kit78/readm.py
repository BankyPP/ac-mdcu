# python3 kit78/readm.py <dump> <แพตช์> <key> …  → อ่านเฉลยฉบับรวม (ของเดิม+แพตช์) เหมือนที่ขึ้นเว็บ ใช้สุ่มอ่านก่อน ship
import json,sys
A=json.load(open(sys.argv[1]));P=json.load(open(sys.argv[2]))
for k in sys.argv[3:]:
  e={**A[k],**P[k]};print('\n##',k)
  for c in ('interp','why'):print(c+':',e[c])
  for a,b in e['wrong'].items():print(' '+a,b)
  print('trap:',e['trap']);print(*[' - '+x for x in e['summary']],sep='\n');print('ความเห็น:',e['opinion']);print('จำ:',e['mnemonic']);print(*[' > '+x for x in e['variants']],sep='\n')
