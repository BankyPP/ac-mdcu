# patch(ไฟล์gen,{ข้อ:{'m+':..,'o':..,'y+':..}}) แก้ dict O โดยแทรกบรรทัดก่อน dst.gen
import re
def patch(f,E):
  s=open(f).read();i=s.rindex('dst.gen(');a=''
  for k,e in E.items():
    for c,t in e.items():
      if c=='y+':a+=f"O[{k}]['Y']+=' '+{t!r}\n"
      elif c=='v':
        for vi,vt in t.items():a+=f"O[{k}].setdefault('v',{{}})[{vi!r}]={vt!r}\n"
      else:a+=f"O[{k}][{c!r}]={t!r}\n"
  open(f,'w').write(s[:i]+a+s[i:])
