# python3 kit78/vdup.py <dump> <ชุด> … → หาคำที่เติมท้ายโจทย์แบบใหม่ (v) / ความเห็น (o) / ช่วยจำ (m) ซ้ำกับข้อความเดิมของช่องนั้น
import json,re,sys
A=json.load(open(sys.argv[1]));H=lambda s:re.sub('<[^>]+>','',s)
for n in sys.argv[2:]:
  s=open(f'kit78/src_len/{n}.py').read();ns={};exec(s[:s.index('import json;')],ns)
  for k,a in ns['P'].items():
    q=A[ns['K']+k]
    for i,t in a.get('v',{}).items():
      o=H(q['variants'][int(i)])
      for j in range(0,max(1,len(t)-6)):
        if len(t)>=7 and t[j:j+8] in o and not re.match('^[A-Za-z /-]+$',t[j:j+8]):print(ns['K']+k,'v'+i,t,'⟵',o[-70:]);break
