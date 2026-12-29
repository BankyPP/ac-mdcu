# python3 kit78/fin.py <ชุด_NN> <prefix ||> → รวม /tmp/p/<ชุด_NN>_*.txt (เนื้อใน dict) + /tmp/p/ov_<ชุด_NN>.json (เติมท้ายช่องที่ขาด {"ข้อ":{"m":"…","o":"…","y":"…","v0":"…"}}) เป็น kit78/src_len/<ชุด_NN>.py
# ตัวอย่าง: python3 kit78/fin.py YUZU_17 'YUZU||'   แล้ว bash kit78/runl.sh … ดูบรรทัดที่ยังขาด เติมใน ov แล้วรันซ้ำ
import sys,glob,json,os
n,K0=sys.argv[1:3];b=''.join(open(f).read().rstrip()+'\n' for f in sorted(glob.glob(f'/tmp/p/{n}_*.txt')))
ns={};exec("P={"+b+"}",ns);P=ns['P']
ov=f'/tmp/p/ov_{n}.json'
if os.path.exists(ov):
  for k,a in json.load(open(ov)).items():
    for f,x in a.items():
      if f[0]=='v': P[k].setdefault('v',{}); P[k]['v'][f[1]]=(P[k]['v'].get(f[1],'')+' '+x).strip()
      else: P[k][f]=(P[k].get(f,'')+' '+x).strip()
L=[f"K={K0!r}","P={"]
for k,a in P.items():L.append(repr(k)+':'+json.dumps(a,ensure_ascii=False,indent=1)+',')
L+=['}',"import json;json.dump({K+k:v for k,v in P.items()},open('/tmp/add.json','w'),ensure_ascii=False)",'']
open(f'kit78/src_len/{n}.py','w').write('\n'.join(L));print(len(P))
