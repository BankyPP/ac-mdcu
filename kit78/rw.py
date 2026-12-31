# rw.py: อ่านข้อ MCQ Ped แบบย่อที่เห็นช้อยครบ + ช่อง wrong เดิม  python3 kit78/rw.py 'MDCU69|RoB|' 0 16
import json,sys;sys.path.insert(0,'/home/claude/ac-mdcu/kit78')
from pm import T,need
A=json.load(open('/home/claude/ped.json'));K=[k for k in A if k.startswith(sys.argv[1])];a,b=int(sys.argv[2]),int(sys.argv[3])
for i in range(a,min(a+b,len(K))):
  q=A[K[i]];C,O,M,V=need(q)
  print(f"\n@{i} {K[i].split('|')[-1]} C{C}"+''.join(f' {x}{v}' for x,v in(('O',O),('M',M),('V',V)) if v>0)+(' img' if q.get('img') else ''))
  s=T(q['stem']);print('S:',s if len(s)<300 else s[:180]+'…'+s[-115:],'|',' / '.join(('*' if j==q['ans'] else '')+'ABCDEFGH'[j]+' '+T(o)[:50] for j,o in enumerate(q['opts'])))
  if C>0:
    print('Y:',T(q['why'])[:90]);print('W:',' ¦ '.join(j+' '+T(x)[:32] for j,x in q['wrong'].items()))
    print('s:',' / '.join(T(x)[:40] for x in q['summary']))
  if O>0:print('O:','…'+T(q['opinion'])[-50:])
  if M>0:print('M:',T(q['mnemonic']))
  if V>0:print('V:',' ¦ '.join(f'{j}:'+T(x)[-55:] for j,x in sorted(enumerate(q['variants']),key=lambda z:len(T(z[1])))[:2]))
