# ตรวจความยาวรายบรรทัด (บทเรียน L99.05): summary 7 bullet ≥ 65 · variants 4 ≥ 75 · interp ≥ 120 · trap ≥ 110 · opinion ≥ 160 · why ≥ 550 → ต้องได้ BITS 0 · python3 parts/fill/src_unit/bitchk.py parts/fill/l99.06_r01.json
import json,re,sys
T=lambda x:len(re.sub(r'<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').replace('&#8203;',''))
bad=0
for f in sys.argv[1:]:
  for k,q in json.load(open(f,encoding='utf-8')).items():
    o=[]
    if len(q['summary'])!=7: o.append(f"sum#{len(q['summary'])}")
    if len(q['variants'])!=4: o.append(f"var#{len(q['variants'])}")
    o+=[f's{i}:{T(x)}' for i,x in enumerate(q['summary']) if T(x)<65]
    o+=[f'v{i}:{T(x)}' for i,x in enumerate(q['variants']) if T(x)<75]
    for c,mn in (('interp',120),('trap',110),('opinion',160),('why',550)):
      if T(q[c])<mn:o.append(f'{c}:{T(q[c])}')
    if o: bad+=1; print(k,' '.join(o))
print('BITS',bad)
