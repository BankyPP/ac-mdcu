import json,sys,re
A=json.load(open('/home/claude/si.json'));P=json.load(open(f'/home/claude/ac-mdcu/parts/explain/si_data_obgyn/zzL_{sys.argv[1]}.json'))
for s in sys.argv[2:]:
  k=[x for x in P if x.endswith('|'+s)][0];q={**A[k],**P[k]};T=lambda x:x.replace('&lt;','<').replace('&gt;','>').replace('<b>','*').replace('</b>','*')
  n=len(A[k]['summary'])
  print(f"\n## {k} {A[k]['stem'][:140]} → {A[k]['opts'][A[k]['ans']]}\nY {T(q['why'])[-620:]}\nS {' / '.join(T(x) for x in q['summary'][n:])}\nO {T(q['opinion'])}\nM {T(q['mnemonic'])}\nV {' ¦ '.join(T(x) for x in q['variants'])}")
