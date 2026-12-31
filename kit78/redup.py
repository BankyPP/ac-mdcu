# redup.py PED65A_01 … → วลี ≥22 ตัวใน bullet/why ที่เติม ซึ่งซ้ำกับข้อความเดิมของข้อเดียวกัน (อ่านแบบย่อมองไม่เห็นครบ จึงต้องเช็ค)
import json,sys,re;N=22
A=json.load(open('/home/claude/ped.json'));T=lambda s:re.sub(r'<[^>]+>','',s).replace('&lt;','<').replace('&gt;','>')
for f in sys.argv[1:]:
  P=json.load(open(f'/home/claude/ac-mdcu/parts/explain/data_ped/zzL_{f}.json'))
  for k,q in P.items():
    a=A[k];old=T(' ¦ '.join([a['why'],a['trap'],*a['summary'],*a['wrong'].values()]))
    nw=[('s',T(x)) for x in q.get('summary',[]) if x not in a['summary']]
    w=T(q.get('why',''));o=T(a['why']);i=0
    while i<min(len(w),len(o)) and w[i]==o[i]:i+=1
    j=0
    while j<min(len(w),len(o))-i and w[-1-j]==o[-1-j]:j+=1
    nw.append(('y',w[i:len(w)-j]))
    for t,x in nw:
      i=0
      while i<len(x)-N:
        if x[i:i+N] in old:
          j=N
          while i+j<len(x) and x[i:i+j+1] in old:j+=1
          print(k.split('|',1)[1],t,repr(x[max(0,i-12):i+j+12]),'~',j);i+=j
        else:i+=1
