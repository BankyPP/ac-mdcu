# python3 kit78/sett.py kit78/src_len/<ชุด>_NN.py < แก้.json  → แก้ค่าช่องทีละจุดหลังด่านบอกว่าสั้น [[ข้อ, ช่อง, ค่า]] · ช่อง: o m t y (แทน) · v0–v3 · y+ s0+ s1+ (ต่อท้าย) · s+ (bullet ใหม่)
# แก้ค่าช่องในไฟล์ src_len: stdin JSON [[ข้อ, ช่อง, ค่า]] ; ช่อง o/m/t/y หรือ v0..v3 หรือ y+ s+ (ต่อท้าย)
import sys,json,re
f=sys.argv[1];src=open(f).read();ns={}
exec(src.split('import json;json.dump')[0],ns);P=ns['P'];K=ns['K']
for k,c,v in json.load(sys.stdin):
  a=P[k]
  if c[0]=='v':a.setdefault('v',{})[c[1]]=v
  elif c=='y+':a['y']+=' '+v
  elif c=='s+':a['s'].append(v)
  elif c=='s0+':a['s'][0]+=' '+v
  elif c=='s1+':a['s'][1]+=' '+v
  else:a[c]=v
L=["K="+repr(K),"P={"]
for k,a in P.items():L.append(repr(k)+':'+json.dumps(a,ensure_ascii=False,indent=1)+',')
L+=['}',"import json;json.dump({K+k:v for k,v in P.items()},open('/tmp/add.json','w'),ensure_ascii=False)",'']
open(f,'w').write('\n'.join(L))
