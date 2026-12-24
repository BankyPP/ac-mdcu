# เติมความยาวท้ายช่อง: python3 parts/fill/src_unit/addbit.py <src.py> <d.json>  d.json = {"ข้อ":{"summary":"bullet ใหม่","trap":"ต่อท้าย","opinion":"ต่อท้าย","interp":"ต่อท้าย"}}
import sys,json,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read(); D=json.loads(open(sys.argv[2],encoding='utf-8').read())
for n,d in D.items():
    a=s.index(f'mk(Q,{n},'); b=s.find('mk(Q,',a+5); b=len(s) if b<0 else b
    blk=s[a:b]
    if 'summary' in d:
        i=blk.index('],\nopinion='); blk=blk[:i]+',"'+d['summary']+'"'+blk[i:]
    if 'variants' in d:
        i=blk.index('variants=[')+len('variants=[')
        j=blk.index('"',i); k=blk.index('"',j+1)
        blk=blk[:j+1]+d['variants']+' '+blk[j+1:]
    for f in ('trap','opinion','interp'):
        if f in d:
            i=blk.index(f+'="')+len(f)+2; j=blk.index('",\n',i)
            blk=blk[:j]+d[f]+blk[j:]
    s=s[:a]+blk+s[b:]
open(p,'w',encoding='utf-8').write(s)
