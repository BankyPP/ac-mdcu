# python3 kit78/pk_st.py <dump_st.json> <key>|@a-b …   → พิมพ์ข้อที่จะเขียนแบบอ่านง่าย (@0-39 = ลำดับในวอร์ด)
import json,sys,re
D=json.load(open(sys.argv[1]));K=list(D);ks=[]
for a in sys.argv[2:]:
  if a[0]=='@':i,j=map(int,a[1:].split('-'));ks+=K[i:j+1]
  else:ks.append(a)
for k in ks:
  q=D[k];print('=====',k,'· '+('มีอาจารย์' if q.get('ex') else 'ข้อเขียน'),'· หมวด',q.get('topic'),'·',q.get('title'))
  for f in('stem','gray','imgAlt','sp','notes','key','flag','interp','trap','mnemonic','opinion'):
    if q.get(f):print(f'[{f}]',q[f])
  if q.get('img'):print('[รูปโจทย์]',' '.join(f'img/{x}.jpg' for x in ([q['img']] if isinstance(q['img'],str) else q['img'])))
  if q.get('summary'):print('[summary เดิม]',' / '.join(q['summary']))
  for p in q.get('parts') or []:
    for s in p.get('subs') or []:
      print('-- Q:',s.get('q'));print('   key:',s.get('key'));print('   ans:',s.get('ans'))
      if s.get('exp'):print('   exp:',s['exp'])
  print()
