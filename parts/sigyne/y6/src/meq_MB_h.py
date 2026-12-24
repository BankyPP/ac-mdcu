# helper ของ batch MB (Ro403, Ro404, Ro408)
import json
F='⚠ ไฟล์ไม่บอกคะแนน — marks เป็นค่าประมาณ'
MT='⚠ ไฟล์บอกเวลาแต่ไม่บอกคะแนน — marks เป็นค่าประมาณ'
def P(*a):
    pts=[];kw=[]
    for x in a:
        if len(x)==2: pts.append(x[0]);kw.append([x[1]])
        else:
            pts.append({'label':x[0],'any':[t for t,_ in x[1]],'need':x[2]});kw.append([[r] for _,r in x[1]])
    return {'points':pts,'kw':kw}
def sub(pt,**o):
    o.update(pt);return o
def seq(ro,page,**o):
    d=dict(set='SI134',ro=ro,file='GYN134',sec='Long answer (SEQ)',sa=True,page=page);d.update(o);return d
def meq(ro,page,**o):
    d=dict(set='SI134',ro=ro,file='GYN134',sec='Case (MEQ)',page=page,orig='MEQ');d.update(o);return d
def save(n,L):
    json.dump(L,open(f'/home/claude/ac-mdcu/parts/sigyne/y6/meq_MB_{n}.json','w'),ensure_ascii=False,indent=1);print(n,len(L))
