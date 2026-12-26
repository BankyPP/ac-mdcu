# python3 kit78/pk_st.py <dump_st.json> <key>|@a-b …   → พิมพ์ข้อที่จะเขียนแบบอ่านง่าย (@0-39 = ลำดับในวอร์ด)
import json,sys,re
D=json.load(open(sys.argv[1]));K=list(D);ks=[]
for a in sys.argv[2:]:
  if a[0]=='@':i,j=map(int,a[1:].split('-'));ks+=K[i:j+1]
  else:ks.append(a)
I='si/img/' if 'si_' in sys.argv[1] else 'img/'
IM=lambda v:' '.join(f'{I}{x}.jpg' for x in ([v] if isinstance(v,str) else v))
for k in ks:
  q=D[k];print('=====',k,'· '+('มีอาจารย์' if q.get('ex') else 'ข้อเขียน'),'· หมวด',q.get('topic'),'·',q.get('title'))
  for f in('stem','gray','imgAlt','sp','notes','key','flag','interp','trap','mnemonic','opinion'):
    if q.get(f):print(f'[{f}]',q[f])
  if q.get('img'):print('[รูปโจทย์]',IM(q['img']))
  if q.get('summary'):print('[summary เดิม]',' / '.join(q['summary']))
  for n,p in enumerate(q.get('parts') or [],1):
    t={a:b for a,b in p.items() if a not in('subs','img') and b}
    if t:print(f'[part {n}]',json.dumps(t,ensure_ascii=False))
    if p.get('img'):print('[รูปโจทย์ — part]',IM(p['img']))
    for s in p.get('subs') or []:
      print('-- Q:',s.get('q'));print('   key:',s.get('key'));print('   ans:',s.get('ans'))
      if s.get('exp'):print('   exp:',s['exp'])
  print()
