# python3 kit78/src_ob7579/find.py "regex" [mcq|st] [-f]  → ค้นข้อเดิมในคลัง OB-GYN (ให้คำตอบ/ตัวเลขตรงกัน) · -f = โชว์เฉลยเต็ม
import json,re,sys
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s,ensure_ascii=False)))
a=[x for x in sys.argv[1:] if x!='-f'];F='-f' in sys.argv;r=re.compile(a[0],re.I);w=a[1] if len(a)>1 else 'mcq';n=0
D=json.load(open('/tmp/ob.json' if w=='mcq' else '/tmp/st.json'))
for k,q in D.items():
  h=T(q['stem'])+' '+T(q.get('opts') or q.get('title') or '')+' '+T(q.get('gray') or '')
  if not r.search(h):continue
  n+=1
  if n>(12 if F else 40):print('… มีอีก');break
  if w=='mcq':
    print('■',k,'|',T(q['stem'])[:260],'|',' / '.join(f"{'*' if i==q['ans'] else ''}{T(o)}" for i,o in enumerate(q['opts'])),'| key:',T(q.get('key'))[:80])
    if F:print('   why:',T(q['why']),'\n   summary:',T(q['summary']),'\n   opinion:',T(q['opinion']),'\n   guide:',T(q['guide']))
  else:
    print('■',k,'|',T(q.get('title') or ''),'|',T(q['stem'])[:300])
    if F:
      for p in q['parts']:
        for s in p['subs']:print('   Q:',T(s.get('q'))[:200],'\n   A:',T(s['ans'])[:1200])
      print('   why:',T(q.get('why') or ''),'\n   opinion:',T(q.get('opinion') or ''),'\n   guide:',T(q.get('guide') or ''))
print(n,'ข้อ')
