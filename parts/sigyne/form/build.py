# ต้นแบบ m_*.json + sep.py → si/data_obgyn/meq_b3.js (Short answer Formative) · รันจาก root ของ repo
import json,glob,sys,copy,re
sys.path.insert(0,'parts/sigyne/form')
from meta import M
from sep import SEP
T={c['id']:c for f in sorted(glob.glob('parts/sigyne/form/m_*.json')) for c in json.load(open(f))}
miss=[i for i in M if i not in T]
if miss:print('ยังขาดต้นแบบ',miss)
# รอบในไฟล์รวม → (ปี, Ro) · ชุดที่ไฟล์ไม่บอกรุ่น = ปี "Form" (ผู้ใช้สั่ง 24 ธ.ค. 2026)
R={'401':('SI133','Ro401'),'402':('SI132','Ro402'),'403':('SI133','Ro403'),'404':('Form','Ro404'),'405':('Form','Ro405'),'406':('Form','Ro406'),'407a':('SI132','Ro407'),'407b':('SI133','Ro407'),'407-8':('SI131','Ro407–408'),'409':('Form','Ro409'),'411x':('SI130','Ro411–412'),'411y':('SI131','Ro411–412'),'413a':('Form','Ro413–414 ก'),'413b':('Form','Ro413–414 ข')}
NM={'401':'401 (SI133)','402':'402 (SI132)','403':'403 (SI133)','407a':'407 (SI132)','407b':'407 (SI133)','407-8':'407–408 (SI131)','411x':'411–412 (SI130)','411y':'411–412 (SI131)','413a':'413–414 ชุด ก','413b':'413–414 ชุด ข'}
O='''1.1 405 409 413b
2.1 403 407a 407b 411y
3.1 404 406
3.2 407-8 411y
3.3 411x 413a
3.4 407b 407-8
4.1 404 407b 413a
4.2 401 403 405
4.3 407-8 409
4.4 411x
4.5 405 407a 411y
4.6 413b
4.7 401 402
4.8 407-8 411x
4.9 402 407-8 411x
4.10 411x
4.11 406
4.12 406
5.1 402 407b
5.2 403 413b
5.3 402 407b
6.1 402 404 413a
7.1 404 407b 413a
7.2 409
7.3 401 403 405
7.4 413b
7.5 409
8.1 401 404 407a 411y 413a
8.2 409
8.3 403 405
9.1 403 405 407-8 411x 413a
9.2 407a 407b
9.3 401 404 407-8 411x 413a
9.4 402 405
9.5 402 406 407a 411y
9.6 404 409
9.7 409
9.8 413b
9.9 406 407a 411y
9.10 413b
9.11 401
10.1 401 405 407a 411y
10.2 407b
10.3 403 407-8 409 411x
10.4 402 406
10.5 404 406 413a
10.6 409
10.7 401 405 413b
10.8 407a 411y 413b
10.9 413b
11.1 403 406
12.1 401 404 407b 413a
12.2 409
12.3 403 404 413a
12.4 407-8 411x
12.5 407-8 411x
12.6 406 407a 411y
12.7 401 402 405 407b
12.8 402
12.9 403 407a 411y
12.10 413b'''
O={l.split()[0]:l.split()[1:] for l in O.split('\n')}
# ชุด 403 (SI133) เป็นชุดเดียวกับหน้า OG441 00H1 = ไฟล์ Form_404 → รู้ว่ารอบนี้ถามข้อย่อยไหนจริง
SUB={('10.3','403'):['1','3b'],('9.1','403'):['1','2'],('5.2','403'):['1b','3','2'],('8.3','403'):['1','2'],('3.3','413a'):['1b']}
MERGED={'9.1','10.1','10.3','10.7'}
X={'3.3':{'1b'},'5.2':{'1b'},'10.3':{'3b'}}
import os
IM={x[:-4] for x in os.listdir('si/img')}
def mk(t,st,ro,orig,sids,img,kimg,file,page,note,stem=None,gray=None,ov=None,flag=None):
    c={'set':st,'ro':ro,'file':file,'sec':'Short answer (Formative)','sa':True,'sty':'form','page':page,'orig':orig,'tags':t['tags'],'stem':stem or t['stem'],'gray':(t['gray'] if gray is None else gray),'img':img}
    S=[]
    for n,sid in enumerate(sids,1):
        s=copy.deepcopy(next(x for x in t['subs'] if x['sid']==sid));s.pop('sid')
        if ov and sid in ov:
            q,k=ov[sid]
            if q:s['gray']=q
            s['key']=k
        s['q']=re.sub(r'^\s*\d+[.)]\d*\s*','',s['q']);s['gray']=re.sub(r'^\s*\d+(\.\d+)?[.)]?\s+','',s['gray'])
        if len(sids)>1:s['q']=f"({n}) {s['q']}";s['gray']=f"({n}) {s['gray']}"
        s['exp']+=f"<br><b>ที่ไฟล์เขียน:</b> {s['key']}";s['kimg']=kimg
        if flag:s['flag']=flag
        S.append(s)
    if len(sids)>1 or c['gray']:c['gray']=(c['gray']+' <br>' if c['gray'] else '')+' <br>'.join(s['gray'] for s in S)
    else:c['gray']=S[0]['gray']
    for i in img+kimg:assert i in IM,i
    c['parts']=[{'subs':S}]
    for f in 'interp trap summary opinion mnemonic variants guide'.split():c[f]=t[f]
    c['notes']=note;K_.append((t['id'],sids,c));return c
L=[];K_=[]
for i,rs in O.items():
    if i not in T:continue
    t=T[i]
    for r in rs:
        st,ro=R[r];sids=SUB.get((i,r)) or [s for s in M[i]['subs'] if s not in X.get(i,())]
        n=f"<b>ไฟล์รวม Formative (หน้าโจทย์และหน้าเฉลยของ {i}):</b> ออกรอบ {' · '.join(NM.get(x,x) for x in rs)}<br>"+t['notes']
        fl=None
        if (i,r) in SUB:n+={'413a':'<br><b>เฉพาะรอบนี้:</b> ไฟล์บอกว่าถามแค่แถว E, D และ B','403':'<br><b>เฉพาะรอบนี้:</b> เลือกคำถามตามชุดต้นฉบับ OG441 ซึ่งไฟล์ระบุว่าเป็นชุดเดียวกับ 403'}[r]
        elif i in MERGED:fl='⚠ ไฟล์รวมคำถามจากหลายรอบไว้ด้วยกันและไม่บอกว่ารอบนี้ถามข้อย่อยไหน — ลงให้ครบทุกข้อย่อย'
        if st=='Form':n+='<br><b>ปี Form:</b> ไฟล์ไม่ได้บอกรุ่นของรอบนี้'
        L.append(mk(t,st,ro,i,sids,M[i]['img'],[M[i]['kimg']],'GYNFORM',int(re.sub(r'\D','',i.split('.')[0])),n,flag=fl))
FN={'Ro402':'GYNF402','Ro403':'GYNF403','Ro404':'GYNF404','Ro408':'GYNF408'};PG={'Ro402':lambda n:n,'Ro403':lambda n:n,'Ro404':lambda n:1 if n<5 else 2 if n<9 else 3,'Ro408':lambda n:2*n-1}
for e in SEP:
    if e['m'] not in T:continue
    t=T[e['m']];n=int(e['orig']);ro=e['ro'];k=[f"gk134_form{ro[2:]}_{n}"]+(['gk134_form403_key'] if ro=='Ro403' else [])
    if e['m'].startswith('402.'):note=t['notes']
    else:
        sb={s['sid']:s for s in t['subs']}
        note=f"<b>ไฟล์ Form_{ro[2:]} ลำดับที่ {n}:</b> "+((e['gray'] if e['gray'] is not None else t['gray'])+' ' if (e['gray'] if e['gray'] is not None else t['gray']) else '')+' · '.join(f"“{q or sb[s]['gray']}”" for s,(q,_) in e['sub'].items())+'<br><b>เฉลยในไฟล์:</b> '+'<br>'.join(f"• {v}" for _,v in e['sub'].values())
        note+='<br><b>ที่ปรับในเว็บ:</b> แปลโจทย์เป็นอังกฤษ'+(' · '+e['note'] if e['note'] else '')
    L.append(mk(t,'SI134',ro,str(n),list(e['sub']),[e['img']],k,FN[ro],PG[ro](n),note,e['stem'],e['gray'],e['sub']))
Y=lambda c:-int(re.sub(r'\D','',c['set']) or 0)
L.sort(key=lambda c:(Y(c),c['ro'],[int(x) for x in c['orig'].split('.')]))
ks=[(c['set'],c['ro'],c['orig']) for c in L];assert len(set(ks))==len(ks)
open('si/data_obgyn/meq_b3.js','w').write('/* Short answer (Formative) Gyne SI — สร้างด้วย parts/sigyne/form/build.py ห้ามแก้มือ · ปี Form = ไฟล์รวมไม่บอกรุ่น */\nQB.push(\n'+',\n'.join(json.dumps(c,ensure_ascii=False) for c in L)+'\n);\n')
from collections import Counter
print(len(L),'ข้อ',sum(len(c['parts'][0]['subs']) for c in L),'ข้อย่อย',dict(Counter((c['set'],c['ro']) for c in L)))
KM={}
for i,sids,c in K_:
    for n,s in enumerate(sids,1):KM.setdefault(i,{}).setdefault(s,[]).append(f"{c['set']}|{c['ro']}|{c['orig']}#{n}")
json.dump(KM,open('parts/sigyne/form/keymap.json','w'),ensure_ascii=False,indent=0)
