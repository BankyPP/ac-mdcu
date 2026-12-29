# python3 kit78/tails.py <dump> <slug> <ชุด_NN …>  → ดูรอยต่อของวลีสั้นที่เติมท้ายโจทย์แบบใหม่ (V) และความเห็น (O): …ข้อความเดิม 60 ตัว ⟦ที่เติม⟧ — ต้องอ่านแล้วเข้ากันทุกบรรทัด
import json,re,sys
A=json.load(open(sys.argv[1]));T=lambda s:re.sub('<[^>]+>','',s)
for n in sys.argv[3:]:
  for k,p in json.load(open(f'parts/explain/{sys.argv[2]}/zzL_{n}.json')).items():
    a=A[k];L=[]
    for x,y in zip(a.get('variants') or [],p.get('variants') or []):
      if x!=y and y.startswith(x):L.append('V …'+T(x)[-62:]+' ⟦'+T(y[len(x):]).strip()+'⟧')
    o=a.get('opinion','');q=p.get('opinion')
    if q and q!=o and q.startswith(o):L.append('O …'+T(o)[-62:]+' ⟦'+T(q[len(o):]).strip()+'⟧')
    if L:print(k.split('|',1)[1]);print('\n'.join('  '+z for z in L))
