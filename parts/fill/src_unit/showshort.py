# แสดงช่องที่สั้นกว่าเกณฑ์ bitchk พร้อมข้อความ: python3 parts/fill/src_unit/showshort.py parts/fill/l32_rNN.json
import json,re,sys
T=lambda x:len(re.sub(r'<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&'))
for k,q in json.load(open(sys.argv[1],encoding='utf-8')).items():
    for i,x in enumerate(q['summary']):
        if T(x)<65: print(k,'s',T(x),x)
    for i,x in enumerate(q['variants']):
        if T(x)<75: print(k,'v',T(x),x)
    for c,mn in (('interp',120),('trap',110),('opinion',160),('why',550)):
        if T(q[c])<mn: print(k,c,T(q[c]),q[c][-80:])
