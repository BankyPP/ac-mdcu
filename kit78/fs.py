# fs(ไฟล์,{ข้อ:{ช่อง:ข้อความต่อท้ายหรือแทน}}) เขียนไฟล์ /tmp/s ใหม่: m+ ต่อท้ายช่วยจำ, อื่นแทน/รวม
import json
def fs(f,E):
  D=eval('{'+open(f).read()+'}')
  for k,e in E.items():
    for c,t in e.items():
      if c.endswith('+'):D[k][c[0]]=D[k].get(c[0],'')+t
      elif c=='v':D[k].setdefault('v',{}).update(t)
      else:D[k][c]=t
  open(f,'w').write('\n'.join(repr(k)+':'+json.dumps(v,ensure_ascii=False)+',' for k,v in D.items())+'\n')
