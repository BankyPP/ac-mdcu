# เติมความรู้ลงเฉลยเดิมโดยไม่เขียนใหม่ทั้งข้อ (ประหยัด usage · ข้อความเดิมที่ดีคงไว้) — กฎ: kit78/LENGTH_RULE.md
# python3 kit78/addk.py <dump.json> <add.json> <แพตช์ออก.json>
# add.json = {key: {i, y, w:{A:…}, t, s:[…] , sa:{"0":…}, o, m, v:{"0":…}, R:{ช่อง:ค่าใหม่ทั้งช่อง}, x:[[ช่อง,เดิม,ใหม่]]}}
#   i = ต่อท้ายตีความโจทย์ · y = แทรกในทำไมถูก ก่อนประโยคที่อ้างไฟล์/คีย์ · w = แทรกก่อน " — จะถูกถ้า/ไม่มีสถานการณ์" (ข้อความถูก: ต่อท้าย) · t = ต่อท้ายกับดัก
#   s = bullet ใหม่ต่อท้ายสรุป · sa = ต่อท้าย bullet เดิมลำดับที่ (เริ่ม 0) · o = ต่อท้ายความเห็น · m = ช่วยจำใหม่ทั้งช่อง · v = ต่อท้ายโจทย์แบบใหม่ลำดับที่ · R = แทนทั้งช่อง (ใช้เมื่อของเดิมผิด)
import json,re,sys
A=json.load(open(sys.argv[1]));N=json.load(open(sys.argv[2]));P={}
for k,a in N.items():
  q=A[k];o={};bad=set(a)-set('i y w t s sa o m v R x'.split())
  if bad:sys.exit(f'{k}: ไม่รู้จัก {bad}')
  j=lambda x,y:x.rstrip()+' '+y.strip()
  if 'i' in a:o['interp']=j(q['interp'],a['i'])
  if 'y' in a:
    s=q['why'];c=[m.start() for m in re.finditer(' · ',s) if re.search('ไฟล์|คีย์|ผู้จด',s[m.start():])]
    c=[x for x in c if re.search('ไฟล์|คีย์|ผู้จด',s[x:x+60])] or c[-1:]
    o['why']=s[:c[-1]].rstrip()+' '+a['y'].strip()+s[c[-1]:] if c else j(s,a['y'])
  if 'w' in a:
    w=dict(q['wrong'])
    for L,t in a['w'].items():
      s=w[L];m=list(re.finditer(r' — (?=จะถูก|ไม่มีสถานการณ์)',s));w[L]=s[:m[-1].start()].rstrip()+' '+t.strip()+s[m[-1].start():] if m else j(s,t)
    o['wrong']=w
  if 't' in a:o['trap']=j(q['trap'],a['t'])
  if 's' in a or 'sa' in a:
    S=list(q['summary'])
    for i,t in a.get('sa',{}).items():S[int(i)]=j(S[int(i)],t)
    o['summary']=S+a.get('s',[])
  if len(re.sub('<[^>]+>','',a.get('o','x'*40)))<18:print('⚠ ความเห็นที่เติมสั้นจนเหมือนเติมคำ:',k,a['o'])
  if 'o' in a:o['opinion']=j(q['opinion'],a['o'])
  if 'm' in a:o['mnemonic']=a['m']
  if 'v' in a:
    V=list(q['variants'])
    for i,t in a['v'].items():V[int(i)]=j(V[int(i)],t)
    o['variants']=V
  o.update(a.get('R',{}))
  for F,x,y in a.get('x',[]):   # แก้คำผิดเฉพาะจุดในข้อความเดิม [[ช่อง, เดิม, ใหม่]]
    z=json.dumps(o.get(F,q[F]),ensure_ascii=False);x,y=json.dumps(x,ensure_ascii=False)[1:-1],json.dumps(y,ensure_ascii=False)[1:-1]
    if z.count(x)!=1:sys.exit(f'{k}: x พบ {z.count(x)} ที่ | {x[:50]}')
    o[F]=json.loads(z.replace(x,y))
  P[k]=o
json.dump(P,open(sys.argv[3],'w'),ensure_ascii=False,indent=1);print(len(P),'ข้อ →',sys.argv[3])
