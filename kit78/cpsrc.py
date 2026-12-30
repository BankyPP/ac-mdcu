# คัดลอกข้อความเติมจากชุดที่ทำแล้ว (ข้อเหมือนกันแต่ dq.py จับคู่ไม่เจอ) → /tmp/p/<ชุด>_2.txt · ใช้: from cpsrc import add; add('SI129_411',{'6':('SI130_411','27',{'y':'ต่อท้าย why','s':'ต่อท้าย bullet','o':'..'})})
import json,glob,re
def src(f):
  s=open(f'/home/claude/ac-mdcu/kit78/src_len/{f}.py').read();i=s.index('import json;');ns={};exec(s[:i],ns);return ns['P']
def add(out,items):
  # items: key -> (srcfile, srckey, extra dict)
  L=[]
  for k,(f,sk,ex) in items.items():
    a=json.loads(json.dumps(src(f)[sk]))
    for c,t in ex.items():
      if c in('s','v','x','R','m','o') : 
        if c=='s':a['s']=a.get('s',[]);a['s'][-1]+=t
        else:a[c]=t
      else:a[c]=(a.get(c,'')+' '+t).strip()
    L.append(repr(k)+':'+json.dumps(a,ensure_ascii=False)+',')
  open(f'/tmp/p/{out}_2.txt','w').write('\n'.join(L)+'\n')
