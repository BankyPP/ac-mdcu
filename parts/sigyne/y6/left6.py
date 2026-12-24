# python3 parts/sigyne/y6/left6.py → ต่อ batch: ข้อที่ยังไม่มีเฉลย + ช่วงตระกูลที่เหลือ
import json,glob
B=json.load(open('parts/sigyne/y6/batches6.json'));D=set()
for f in glob.glob('parts/explain/si_data_obgyn/zq*.json'): D|=set(json.load(open(f)))
t=n=0
for b,F in B.items():
    L=[i for i,f in enumerate(F,1) if any(k not in D for k in ([] if f['old'] else [f['main']])+[s['key'] for s in f['sib']])]
    K=[k for f in F for k in ([] if f['old'] else [f['main']])+[s['key'] for s in f['sib']]];d=sum(k in D for k in K);t+=len(K);n+=d
    print(b,f'{d}/{len(K)}','ตระกูลที่เหลือ:',L if len(L)<len(F) else 'ทั้งหมด')
print('รวม',n,'/',t)
