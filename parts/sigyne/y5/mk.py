# from mk import *  → F(key, interp=…, why=…, tail=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
#   S(sibkey, mainkey, tail=…, opinion=…, wrong={ตัวอักษรของข้อพี่น้อง: …เฉพาะช้อยที่ข้อหลักไม่มี}, interp=(ถ้ารายละเอียดโจทย์ต่าง), why=(ถ้าต้องเขียนใหม่))
#   B(mainkey130, [วลีที่จะทำตัวหนา…], why=(ตัดท้ายไฟล์ออกแล้ว ถ้าอัตโนมัติตัดผิด)) เตรียมเฉลย SI130 ที่มีแล้วให้ใช้เป็นข้อหลัก
#   R(key, rec=…, key_=…) ถอดข้อความจากรูปไฟล์แยก rotate / Key (เฉพาะ SI133)      T(key,[tag…]) แก้แท็ก      save('NN')
import json,re,glob,os
_R=os.path.dirname(os.path.abspath(__file__))+'/../../../'
A=json.load(open('/tmp/all_gy.json'));L='ABCDEFGH';P={};M={};TR={};TG={}
N=lambda s:re.sub(r'[^a-z0-9ก-๙]+',' ',re.sub(r'\([^)]*\)','',s.lower())).strip()
_E={}
for f in glob.glob(_R+'parts/explain/si_data_obgyn/zq*.json'): _E.update(json.load(open(f)))
def F(key,why,tail,**k):
    q=A[key];M[key]=dict(k,why=why);w={L[i] for i in range(len(q['opts'])) if i!=q['ans']};assert set(k['wrong'])==w,(key,'wrong ต้องเป็น',w)
    P[key]=dict(k,why=why+' · '+tail)
def B(key,phr=(),why=None):
    e=json.loads(json.dumps(_E[key]));c=why or re.split(r' · (?=(?:ไฟล์|ตรง|คีย์|เฉลยในไฟล์|รุ่นพี่))',e['why'])[0]
    used=set()
    def b(s):
        for p in sorted(phr,key=len,reverse=True):
            if p in s and '<b>' not in s: used.add(p); return s.replace(p,f'<b>{p}</b>',1)
        return s
    e['why']=b(c)
    for f in('interp','trap'): e[f]=b(e[f])
    e['wrong']={x:b(v) for x,v in e['wrong'].items()}
    for f in('summary','variants'): e[f]=[b(v) for v in e[f]]
    miss=[f+' '+str(x)+': '+v for f in('wrong',) for x,v in e[f].items() if '<b>' not in v]+[f'{f}[{i}]: '+v for f in('summary','variants') for i,v in enumerate(e[f]) if '<b>' not in v]+[f+': '+e[f] for f in('interp','why','trap') if '<b>' not in e[f]]
    if miss: print('ยังไม่มีตัวหนา',key,*miss,sep='\n   ')
    M[key]=e
def S(key,main,tail,opinion,wrong=None,**ov):
    if main not in M: M[main]=dict(_E[main],why=re.split(r' · (?=(?:ไฟล์|ตรง|คีย์|เฉลยในไฟล์|รุ่นพี่))',_E[main]['why'])[0])
    m=M[main];q=A[key];o=A[main]['opts'];w={}
    for i,x in enumerate(q['opts']):
        if i==q['ans']: continue
        if wrong and L[i] in wrong: w[L[i]]=wrong[L[i]];continue
        j=next((j for j,y in enumerate(o) if N(y)==N(x) and j!=A[main]['ans']),None)
        if j is None: raise SystemExit(f'{key}: ช้อย {L[i]} "{x}" ข้อหลักไม่มี ต้องเขียนใน wrong')
        w[L[i]]=m['wrong'][L[j]]
    d={f:ov.get(f,m[f]) for f in('interp','trap','summary','mnemonic','guide','variants')}
    P[key]=dict(d,why=ov.get('why',m['why'])+' · '+tail,wrong=w,opinion=opinion)
def R(key,rec,key_=None): TR[key]=dict(rec=rec,key=key_)
def T(key,tags): TG[key]=tags
def save(n):
    json.dump(P,open(_R+f'parts/explain/si_data_obgyn/zqY{n}.json','w'),ensure_ascii=False,indent=1)
    if TR: json.dump(TR,open(_R+f'parts/sigyne/y5/n133_{n}.json','w'),ensure_ascii=False,indent=1)
    if TG: json.dump(TG,open(_R+f'parts/sigyne/y5/tag_{n}.json','w'),ensure_ascii=False)
    print('บันทึก',len(P),'ข้อ',len(TR),'ถอดไฟล์')
