# python3 kit78/numadd.py <dump> <ชุด_NN …>  → ตัวเลขใน "ข้อความที่เติม" ที่ไม่มีในข้อเดิม (โจทย์ ช้อย เฉลยเดิม) — ทุกบรรทัดต้องเทียบแหล่งจริงก่อนขึ้นเว็บ (ผู้ใช้สั่ง 29 ธ.ค. 2026) · ใช้กับชุดที่ขึ้นเว็บแล้วได้ด้วย (งานย้อนตรวจ 79B 78B 78C 78D)
import json,re,sys,subprocess
A=json.load(open(sys.argv[1]));T=lambda s:re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s,ensure_ascii=False)).replace('&lt;','<').replace('&gt;','>')
N=r'\d[\d,]*(?:\.\d+)?(?:[–\-/]\d[\d,]*(?:\.\d+)?)*';n=0
def walk(a):
  for c,x in a.items():
    if c in 'iyto' or c=='m':yield c,x
    elif c in('w','v','sa'):yield from((c+l,t) for l,t in x.items())
    elif c=='s':yield from((f's+{i}',t) for i,t in enumerate(x))
    elif c=='R':yield from((f'R.{l}',T(t)) for l,t in x.items())
for f in sys.argv[2:]:
  subprocess.run(['python3',f'kit78/src_len/{f}.py'],check=True)
  for k,a in json.load(open('/tmp/add.json')).items():
    base=T(A[k])
    for c,t in walk(a):   # ข้อที่ขึ้นเว็บแล้ว dump มีข้อความที่เติมอยู่ → ตัดออกก่อนเทียบ
      if T(t).strip():base=base.replace(T(t).strip(),' ')
    old=set(re.findall(N,base))|set(re.findall(r'\d+(?:\.\d+)?',base))
    for c,t in walk(a):
      t=T(t);z=[m for m in re.finditer(N,t) if m.group() not in old]
      if z:n+=len(z);print(f"{k} [{c}] {' · '.join(m.group() for m in z)}  ⟵ …{t[max(0,z[0].start()-40):z[-1].end()+30]}…")
print('ตัวเลขใหม่',n,'จุด')
