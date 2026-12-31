# แบบย่อสุดของ stk.py (~2.4KB/ข้อ) · python3 kit78/stk2.py <dump> <เริ่ม> <จำนวน>
import json,sys,re
sys.argv,a=[sys.argv[0]],sys.argv
import os;sys.path.insert(0,os.path.dirname(__file__));os.environ['ST']=a[1]
import dst
T=dst.T0
for i in range(int(a[2]),min(int(a[2])+int(a[3]),len(dst.K))):
  q=dst.A[dst.K[i]];o,m,v=dst.need(q);c=2341-dst.core(q)
  p='';
  for x in q.get('parts') or []:p+=T(x.get('vig') or x.get('stem') or x.get('case') or x.get('scenario') or '')+' '
  st=T(q.get('stem') or q.get('vig') or q.get('scenario') or q.get('case') or p)
  print(f"\n@{i} {dst.K[i]} ขาด {c} | {T(q.get('title') or q.get('topic') or '')[:70]}\nS {st[:230]}")
  for z in dst.subs(q):print(' ?',T(z.get('q') or z.get('stem') or z.get('text') or '')[:70],'⇒',T(z.get('ans') or z.get('a') or '')[:75])
  print('Y',T(q['why'])[:330]);print('T',T(q['trap'])[:90]);print('s',' / '.join(T(x)[:46] for x in q['summary']))
  if o>0:print(f'O{o} …',T(q['opinion'])[-60:])
  if m>0:print(f'M{m}',T(q['mnemonic']))
  if v>0:print(f'V{v}',' ¦ '.join(T(x)[-58:] for x in q['variants']))
