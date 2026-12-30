# python3 kit78/addst.py <dump_st.json> <slug> <ไฟล์เติม …>   → เติมกล่องสรุปข้อ MEQ/OSCE โดยเก็บข้อความเดิม แล้วเขียนกลับลงไฟล์ใน parts/station_explain/<slug>/ ที่ข้อนั้นอยู่
# ไฟล์เติม = เนื้อใน dict {'<ลำดับข้อใน showst>': {i,y,w:{'0':…},t,s:[…],sa,o,m,v,R,x}} คีย์เหมือน addk.py แต่ w ใช้ลำดับ 0–4 · dump ต้องเป็นฉบับก่อนแก้ (ห้าม dump ทับระหว่างชุด รันซ้ำได้)
# จบแล้วรันด่าน gate_st.py ให้เฉพาะข้อที่แก้ + ตรวจตัวหนา/คำห้าม
import json,sys,glob,subprocess,re
D,SL=sys.argv[1:3];A=json.load(open(D));K=list(A);N={}
for f in sys.argv[3:]:
  for k,v in eval('{'+open(f).read()+'}').items():N[K[int(k)] if k.isdigit() else k]=v
F='interp why wrong trap summary mnemonic guide opinion variants'.split()
q0={k:{**{f:A[k][f] for f in F},'wrong':{str(i):x for i,x in enumerate(A[k]['wrong'])}} for k in N}
json.dump(q0,open('/tmp/_a.json','w'),ensure_ascii=False);json.dump(N,open('/tmp/_n.json','w'),ensure_ascii=False)
r=subprocess.run(['python3','kit78/addk.py','/tmp/_a.json','/tmp/_n.json','/tmp/_o.json'],capture_output=True,text=True);print(r.stdout.strip()+r.stderr[-300:])
if r.returncode:sys.exit(1)
O=json.load(open('/tmp/_o.json'));G={}
for k in N:
  e={**q0[k],**O[k]};w=e['wrong'];e['wrong']=[w[i] for i in sorted(w,key=int)] if isinstance(w,dict) else w;G[k]=e
left=set(G)
for p in sorted(glob.glob(f'parts/station_explain/{SL}/*.json')):
  d=json.load(open(p));h=[k for k in d if k in G]
  if h:
    for k in h:d[k]={f:G[k][f] for f in d[k]}
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);left-=set(h)
if left:print('ไม่พบไฟล์:',left)
json.dump(G,open('/tmp/_g.json','w'),ensure_ascii=False)
r=subprocess.run(['python3','kit78/gate_st.py',D,'/tmp/_g.json'],capture_output=True,text=True).stdout
for i,k in enumerate(K):r=r.replace(k+':',f'@{i}:')
print(r[-3500:])
T=lambda s:re.sub('<[^>]+>','',s)
for k,a in N.items():
  for x in a.get('s',[]):
    b=''.join(re.findall('<b>(.*?)</b>',x))
    if not b or len(b)>.9*len(T(x)):print('ตัวหนา s:',K.index(k),x[:60])
  if 'y' in a and '<b>' not in a['y']:print('y ไม่มีหนา',K.index(k))
