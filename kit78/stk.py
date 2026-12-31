# python3 kit78/stk.py <dump_st.json> <เริ่ม> <จำนวน>  → showst.py ฉบับย่อกว่า (ตัดช่องข้อผิด/กับดัก/สรุปให้สั้น) ใช้ตอนเติมกล่องสรุป MEQ/OSCE
import json,re,sys
T0=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
A=json.load(open(sys.argv[1]));K=list(A);a,n=int(sys.argv[2]),int(sys.argv[3]);S=lambda x:sum(len(T0(i)) for i in x)
for i,k in enumerate(K[a:a+n],a):
  q=A[k];c=S([q['interp'],q['why'],q['trap']]+q['wrong']+q['summary'])
  print(f"\n### @{i} {k[4:]} ขาด {2341-c} {q.get('title') or ''}");print('S:',T0(q.get('stem') or '')[:330])
  for p in q.get('parts') or []:
    for z in p.get('qs') or p.get('subs') or [p]:print(' -',T0(z.get('q') or z.get('t') or '')[:110],'⇒',T0(z.get('ans') or '')[:110])
  y=T0(q['why']);print('Y:',y[:430]);print('w:',' / '.join(T0(x)[:42] for x in q['wrong']));print('T:',T0(q['trap'])[:130]);print('s:',' / '.join(T0(x)[:62] for x in q['summary']))
  o,m,v=len(T0(q['opinion'])),len(T0(q['mnemonic'])),S(q['variants'])
  if o<205:print(f'O({205-o}):',T0(q['opinion'])[-110:])
  if m<62:print(f'M({62-m}):',T0(q['mnemonic']))
  if v<345:print(f'V({345-v}):',' ¦ '.join(f'{j} '+T0(x)[-70:] for j,x in enumerate(q['variants'])))
