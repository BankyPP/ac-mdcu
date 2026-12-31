import json,sys
A=json.load(open('/home/claude/ped.json'))
T=lambda x:x.replace('&lt;','<').replace('&gt;','>').replace('<b>','*').replace('</b>','*')
f=sys.argv[1]
P=json.load(open(f'/home/claude/ac-mdcu/parts/explain/data_ped/zzL_{f}.json'))
for s in sys.argv[2:]:
  k=[x for x in P if x.endswith('|'+s)][0];q={**A[k],**P[k]}
  print(f"\n## {k.split('|')[-1]} {T(q['stem'])[:130]} → {q['opts'][q['ans']][:60]}\nI {T(q['interp'])}\nY {T(q['why'])}\nW {' ¦ '.join(T(x) for x in q['wrong'].values())}\nT {T(q['trap'])}\nS {' / '.join(T(x) for x in q['summary'])}\nO {T(q['opinion'])}\nM {T(q['mnemonic'])}\nV {' ¦ '.join(T(x) for x in q['variants'])}")
