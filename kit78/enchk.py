# enchk.py 'MDCU66|RoA|=pa661' … → คำอังกฤษใน y ที่ไม่พบในโจทย์/ช้อย/เฉลยเดิม (จับการตัดช้อยที่ไม่มีจริง) รันจาก /home/claude/g
import sys,re,json,importlib,io,contextlib
sys.path[:0]=['/home/claude/g','/home/claude/ac-mdcu/kit78']
import pm;pm.gen=lambda *a:None
A=json.load(open('/home/claude/ped.json'))
for a in sys.argv[1:]:
  p,f=a.split('=');O=importlib.import_module(f).O;K=[k for k in A if k.startswith(p)]
  for i,e in O.items():
    o=re.sub('<[^>]+>','',json.dumps(A[K[i]],ensure_ascii=False)).lower()
    x=[w for w in set(re.findall(r'[A-Za-z][A-Za-z0-9-]{1,}',re.sub('<[^>]+>','',e.get('y','')))) if w.lower() not in o]
    if x:print(f'{f} @{i} {K[i]}',x,'|',' / '.join(z[:30] for z in A[K[i]]['opts']))
