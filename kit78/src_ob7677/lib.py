# ข้อสอบเก่า OB-GYN 76/77 MCQ: B(...) = โจทย์ (→ parts/ob7677/<name>.json) · E(...) = เฉลย (→ parts/explain/data_obgyn/zq<name>.json)
import json,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
NK='ไม่มีเฉลยในไฟล์ (เฉลยโดย Claude)'
RC=lambda x:NK+' — ผู้จดใส่คำตอบไว้: '+x
class S:
  def __init__(s,name,st,ro,file,kfile):s.n,s.st,s.ro,s.f,s.k=name,st,ro,file,kfile;s.b=[];s.e={}
  def B(s,orig,page,tp,tg,stem,gray,opts,ans,key,notes,page2='-',**kw):
    assert len(opts)==5 and 0<=ans<5 and 1<=len(tg)<=4
    s.b.append(dict(set=s.st,ro=s.ro,file=s.f,kfile=s.k,page=page,page2=page2,orig=orig,stem=stem,gray=gray,opts=opts,ans=ans,key=key,notes=notes,tp=tp,tg=tg,**kw));s.c=orig
  def E(s,**kw):s.e[f'{s.st}|{s.ro}|{s.c}']=kw
  def save(s):
    json.dump(s.b,open(R+f'parts/ob7677/{s.n}.json','w'),ensure_ascii=False,indent=1)
    json.dump(s.e,open(R+f'parts/explain/data_obgyn/zq{s.n}.json','w'),ensure_ascii=False,indent=1);print(s.n,len(s.b),len(s.e))
