# ใส่ opinion ใหม่ + แก้ถ้อยคำ "ไม่มีเฉลย" หลังได้คีย์ไฟล์ที่ 2 (76B MEQ + short ans รวม) · รันครั้งเดียว 1 ม.ค. 2027
import json,glob,re
st=json.load(open('/tmp/st.json'));OP={}
for f in('76Bkey2','sakey'):OP.update(json.load(open(f'/tmp/op_fx_7579_{f}.json')))
left=dict(OP);n=0
S=lambda o,f:json.dump(o,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def w(s):
  s=s.replace('แต่โจทย์พิมพ์ ไม่มีลายมือเฉลย','แต่โจทย์พิมพ์ในไฟล์แรก ส่วนเฉลยอยู่ในไฟล์คีย์ที่ 2')
  return s.replace('ไม่มีลายมือเฉลย','เฉลยอยู่ในไฟล์คีย์ที่ 2')
for f in sorted(glob.glob('parts/station_explain/data_obgyn/st_0*.json')):
  raw=open(f,encoding='utf-8').read();d=json.loads(raw);ch=0
  for k in d:
    if k in OP:d[k]['opinion']=OP[k];left.pop(k,None);ch=1
    if k.startswith('MEQ:MDCU76|RoB|'):
      a=d[k];b=w(a.get('why',''))
      if 'why' in a:a['why']=b
      if k.endswith('|MEQ 1') and 'trap' in a:a['trap']=a['trap'].replace('คีย์เว้นช่องที่ 3','คีย์ไฟล์แรกเว้นช่องที่ 3')
      ch=1
  if ch:
    ind=None if '\n' not in raw.strip() else (1 if '\n "' in raw else 0)
    json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=ind);n+=1
print('ไฟล์',n,'ค้าง',list(left))
p='parts/station_fix/data_obgyn/fx_7579_76Bkey2.json';F=json.load(open(p))
for k in F:
  i=0
  for pt in st[k]['parts']:
    for s in pt.get('subs',[]):
      i+=1;y=F[k].setdefault('subs',{}).setdefault(str(i),{})
      e=s.get('exp') or '';e2=w(e).replace('มีแต่โจทย์ ไม่มีเฉลย','ไฟล์แรกมีแต่โจทย์ เฉลยอยู่ในไฟล์คีย์ที่ 2').replace('คีย์ให้ผ่าตัดเป็นอันดับแรก','คีย์ไฟล์แรกให้ผ่าตัดเป็นอันดับแรก (คีย์ไฟล์ที่ 2 ให้ยาก่อน)')
      if e2!=e:y['exp']=e2
      g=s.get('flag') or '';g2=g.replace('โรคที่ 3 ในคีย์ปล่อยว่างไว้','โรคที่ 3 ในคีย์ไฟล์แรกปล่อยว่างไว้').replace('คีย์ไม่ได้พูดถึง Lynch','คีย์ไฟล์แรกไม่ได้พูดถึง Lynch')
      if g2!=g:y['flag']=g2
      if not y:F[k]['subs'].pop(str(i))
S(F,p);print({k[16:]:{i:[a for a in v] for i,v in x['subs'].items()} for k,x in F.items()})
