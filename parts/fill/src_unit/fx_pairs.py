# แก้ src ด้วยคู่ old/new: python3 parts/fill/src_unit/fx_pairs.py <src.py> <pairs.py>  (pairs.py มี P=[(old,new),...] · old ต้องเจอครั้งเดียว · ถ้าพลาดไม่เขียนไฟล์)
import sys
src=sys.argv[1]; pairs=__import__('runpy').run_path(sys.argv[2])['P']
s=open(src,encoding='utf-8').read()
for o,n in pairs:
    c=s.count(o); assert c==1,(c,o[:60]); s=s.replace(o,n)
open(src,'w',encoding='utf-8').write(s); print('fixed',len(pairs))
