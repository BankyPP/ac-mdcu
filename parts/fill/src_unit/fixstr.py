# แทนสตริงในไฟล์ src ทีละคู่: python3 parts/fill/src_unit/fixstr.py <src.py> <pairs.txt>  (pairs.txt = list ของ (เดิม, ใหม่) แบบ Python · เดิมต้องเจอครั้งเดียว)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
R=eval(open(sys.argv[2],encoding='utf-8').read())
for a,b in R:
    if s.count(a)!=1: print('MISS',s.count(a),a[:70]); continue
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
