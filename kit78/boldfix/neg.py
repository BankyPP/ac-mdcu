# python3 kit78/boldfix/neg.py <dump.json> … → หาตัวหนาที่คำปฏิเสธ (ห้าม/เลี่ยง/ไม่มี) หลุดอยู่ข้างนอก · แบบ "…ไม่ได้ «วลีใหม่»" ไม่ใช่ปัญหา
import sys,json;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));import bf,re
for d in sys.argv[1:]:
  D=json.load(open(d));n=0
  for k,q in D.items():
    for c,f,i,raw in bf.lines(q):
      s,b=bf.bolds(raw)
      for a,z in b:
        if re.search(r'(ไม่|ไม่ใช่|ห้าม|ไม่มี|ไม่ต้อง|ไม่ได้|ไม่ควร|เลี่ยง|งด|\bno|\bnot|without)\s?$',s[max(0,a-9):a]) :
          n+=1;print(k,c,s[max(0,a-14):a]+'«'+s[a:z]+'»'+s[z:z+12])
  print(d,n)
