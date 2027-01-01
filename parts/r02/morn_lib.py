"""เคสเต็ม R02 (10–31) สำหรับ Morning MEQ OB-GYN → data_obgyn/morn_meq_r02.js · python3 parts/r02/morn_build.py
CASE(no,k,title,stem_en,[ (info_en,[S(...)…],img?) … ],ex) · ข้อความไทยจากไฟล์ (gray) ดึงจาก cases.py อัตโนมัติ"""
from cases import CASES
OUT=[];EX={}
def S(q,marks,key,ans,pts,exp='',rubric=''):
    points=[];kw=[]
    for p in pts:
        if isinstance(p[1],str): points.append(p[0]);kw.append([p[1]])
        else: points.append({'label':p[0],'any':[a for a,_ in p[1]],'need':p[2]});kw.append([[r] for _,r in p[1]])
    d=dict(q=q,marks=marks,key=key+' (เฉลยในไฟล์)' if key and not key.startswith('ไฟล์ไม่มี') else key,ans=ans,points=points,kw=kw)
    if exp:d['exp']=exp
    if rubric:d['rubric']=rubric
    return d
def CASE(no,k,title,stem,parts,ex):
    c=CASES[no];P=[];n=0
    assert len(parts)==len(c[3]),(no,len(parts),len(c[3]))
    for i,pt in enumerate(parts):
        info,subs=pt[0],pt[1];q=c[3][i][1]
        assert len(subs)==len(q),(no,i,len(subs),len(q))
        d={}
        if i and info:d['info']=info;d['igray']=c[3][i][0]
        if len(pt)>2:d['img']=pt[2];
        d['subs']=[dict(s,gray=q[j]) for j,s in enumerate(subs)]
        P.append(d)
    o=dict(rid='R02-'+no,k=k,orig='ข้อ '+no,page=c[1],title=title,stem=stem,gray=c[3][0][0],parts=P);o.update(ex);OUT.append(o);EX[no]=ex
def ADD(no,**k):
    """เติมความรู้: wrong={i:ข้อความแทรกก่อน ' — จะถูก'} summary=[bullet เพิ่ม] trap/interp/why/opinion=ต่อท้าย variants={i:แทนที่}"""
    e=EX[no];o=next(c for c in OUT if c['rid']=='R02-'+no)
    for f,v in k.items():
        if f=='summary': e[f]=e[f]+v
        elif f=='variants':
            for i,x in v.items(): e[f][i]=x
        elif f=='wrong':
            for i,x in v.items():
                a,s,b=e[f][i].partition(' — จะถูก'); e[f][i]=a+' '+x+s+b
        elif f=='why':
            a,s,b=e[f].rpartition(' · '); e[f]=a+' '+v+s+b
        else: e[f]=e[f]+' '+v
        o[f]=e[f]
