# python3 rep.py <src.py> <pairs.txt>  — แต่ละคู่: บรรทัด old แล้วบรรทัด new · คั่นคู่ด้วยบรรทัดว่าง · ต้องเจอ old ครั้งเดียว
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
txt=open(sys.argv[2],encoding='utf-8').read().strip('\n')
for blk in txt.split('\n\n'):
    a,b=blk.split('\n',1)
    c=s.count(a); assert c==1,(c,a); s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s); print('ok')
