# python3 kit78/numst.py <dump_st.json ก่อนแก้> <ไฟล์เติม…>  → ตัวเลขที่เติมใหม่ซึ่งไม่มีในข้อนั้นเดิม (MEQ/OSCE) ต้องเทียบแหล่งก่อนขึ้นเว็บ
import json,re,sys
A=json.load(open(sys.argv[1]));K=list(A);n=0
for f in sys.argv[2:]:
  for k,v in eval('{'+open(f).read()+'}').items():
    o=json.dumps(A[K[int(k)]],ensure_ascii=False);t=re.sub('<[^>]+>','',json.dumps(v,ensure_ascii=False))
    for m in re.finditer(r'\d[\d.,:/–\-]*',re.sub(r'"\d"(?=:)','""',t)):
      t2=re.sub(r'"\d"(?=:)','""',t);x=m.group().strip('.,:/–-')
      if not re.search(r'(?<!\d)'+re.escape(x)+r'(?!\d)',o):n+=1;print(f'@{k}',x,'⟵',t2[max(0,m.start()-40):m.end()+30])
print('ตัวเลขใหม่',n,'จุด')
