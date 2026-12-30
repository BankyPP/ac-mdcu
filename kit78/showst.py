# python3 kit78/showst.py <dump_st.json> <ลำดับเริ่ม> <จำนวน> [ความยาว ans ต่อข้อย่อย]  → อ่านแบบย่อก่อนเติมกล่องสรุปข้อ MEQ/OSCE (เลขท้าย = ยังขาดกี่ตัว · O/M/V โชว์เฉพาะที่ยังสั้น)
import json,re,sys
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
T0=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s)).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
A=json.load(open(sys.argv[1]));K=list(A);a,n=int(sys.argv[2]),int(sys.argv[3]);W=int(sys.argv[4]) if len(sys.argv)>4 else 420;S=lambda x:sum(len(T0(i)) for i in x)
for i,k in enumerate(K[a:a+n],a):
  q=A[k];c=S([q['interp'],q['why'],q['trap']]+q['wrong']+q['summary'])
  print(f"\n### @{i} {k} ขาด {2341-c} | {q.get('title')}{' | มีรูป' if q.get('img') else ''}{' | อาจารย์' if q.get('ex') else ''}");print('S:',T(q.get('stem'))[:520])
  for p in q.get('parts') or []:
    for z in p.get('qs') or p.get('subs') or [p]:print(' -',T(z.get('q') or z.get('t') or '')[:200],'⇒',T(z.get('ans') or '')[:W])
  print('Y:',T0(q['why']));[print(f' w{j}',T0(x)) for j,x in enumerate(q['wrong'])];print('T:',T0(q['trap']));[print(f' s{j}',T0(x)) for j,x in enumerate(q['summary'])]
  o,m,v=len(T0(q['opinion'])),len(T0(q['mnemonic'])),S(q['variants'])
  if o<205:print(f'O({205-o}):',T0(q['opinion'])[-130:])
  if m<62:print(f'M({62-m}):',T0(q['mnemonic']))
  if v<345:print(f'V({345-v}):',' ¦ '.join(f'{j} '+T0(x) for j,x in enumerate(q['variants'])))
