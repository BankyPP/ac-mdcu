# python3 swp.py <src.py> n:cur:target [...]  — ย้ายช้อยถูกจากตำแหน่ง cur ไป target (สลับ 2 ช้อย + เปลี่ยนคีย์ wrong)
import sys,re,ast
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
blocks=re.split(r'(?=\nmk\(Q,)',s)
for arg in sys.argv[2:]:
    n,cur,tgt=arg.split(':'); ci='ABCDE'.index(cur); ti='ABCDE'.index(tgt)
    k=[i for i,b in enumerate(blocks) if b.startswith(f'\nmk(Q,{n},')][0]; b=blocks[k]
    m=re.search(r'\nopts=(\[.*?\]),\n',b); o=ast.literal_eval(m.group(1)); o[ci],o[ti]=o[ti],o[ci]
    b=b[:m.start(1)]+'['+','.join('"'+x.replace('"','\\"')+'"' for x in o)+']'+b[m.end(1):]
    wm=re.search(r'\nwrong=\{',b); i=wm.end()
    seg_end=b.index('\ntrap=',i)
    seg=b[i:seg_end]
    seg=re.sub(r'(^|\n)"'+tgt+'":',lambda mm:mm.group(1)+'"'+cur+'":',seg,count=1)
    b=b[:i]+seg+b[seg_end:]
    blocks[k]=b
open(p,'w',encoding='utf-8').write(''.join(blocks)); print('ok')
