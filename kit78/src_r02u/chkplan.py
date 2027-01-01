# python3 -B kit78/src_r02u/chkplan.py 6 7 …  ตรวจแผน: จำนวนลงท้าย 50/00 · ทุกประเด็นถูกถามตรง · สัดส่วนเกินไฟล์ 10–15% · row ครบช่อง
import json,sys,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
for t in sys.argv[1:]:
  p=json.load(open(R+f'parts/r02u/plan/{t}.json'));r=p['rows'];e=[];N=len(r)
  if N%50:e.append(f'จำนวน {N} ไม่ลงท้าย 50/00')
  if [x['n'] for x in r]!=list(range(1,N+1)):e.append('เลข n ไม่เรียง 1..N')
  ids=[x['id'] for x in p['points']];used={i for x in r if not x.get('out') for i in x['pts']}|{i for x in r for i in x['pts']}
  m=[i for i in ids if i not in used];bad=sorted({i for x in r for i in x['pts'] if i not in ids})
  if m:e.append('ประเด็นไม่มีข้อ: '+' '.join(m))
  if bad:e.append('pts ไม่มีใน points: '+' '.join(bad))
  o=sum(1 for x in r if x.get('out'));
  if not .10<=o/N<=.15:e.append(f'เกินไฟล์ {o}/{N} = {o/N:.0%} (ต้อง 10–15%)')
  for x in r:
    for k in('ask','ans','pg','angle'):
      if not x.get(k):e.append(f'ข้อ {x["n"]} ขาด {k}')
  s=[(x['ask'],x['ans']) for x in r]
  if len(set(s))<N:e.append('มี row ซ้ำ')
  for x in r:
    if x.get('img') and not any(os.path.exists(R+f'img/{x["img"]}.{z}') for z in('jpg','png')):e.append('ไม่มีรูป '+x['img'])
  print(t,p['title'],'· ประเด็น',len(ids),'· ข้อ',N,'· เกินไฟล์',o,'·','OK' if not e else '❌ '+' | '.join(e))
