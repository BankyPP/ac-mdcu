"""เพดานความยาวเฉลย = เท่า Gen Sx / 78 (ผู้ใช้สั่ง 8 ธ.ค. 2026: "ครั้งหน้าขอแบบเหมือนจริงๆ" — kit78/BRIEF_WRITE.md) · Unit: why ≤750 = p90 ของ L28 ที่ผู้ใช้อนุมัติ (why ของ Unit จบด้วยคำบนสไลด์) ช่องอื่นเพดานเดียวกับ kit78
python3 parts/fill/src_unit/lenchk.py parts/fill/l24_r01.json [...]  → รายการช่องที่เกิน · ต้องได้ OVER 0"""
import json,re,sys
T=lambda x:len(re.sub(r'<[^>]+>','',x if isinstance(x,str) else ''.join(x)).replace('&lt;','<').replace('&gt;','>'))
CAP={'interp':200,'why':750,'trap':230,'summary':950,'opinion':260,'variants':420}
bad=0
for f in sys.argv[1:]:
    for k,q in sorted(json.load(open(f,encoding='utf-8')).items(),key=lambda x:int(x[0])):
        o=[f'{c} {T(q[c])}>{m}' for c,m in CAP.items() if T(q[c])>m]
        o+=[f'wrong{c} {T(w)}>230' for c,w in q['wrong'].items() if T(w)>230]
        if o: bad+=1; print(k,' · '.join(o))
print('OVER',bad)
