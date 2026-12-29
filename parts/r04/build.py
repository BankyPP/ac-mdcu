#!/usr/bin/env python3
"""python3 parts/r04/build.py  (รันจาก root ของ repo) — ตรวจแล้วประกอบ data_subspe/unit_R04-<TAB>.js จาก parts/r04/<tab>_q*.py"""
import glob,importlib.util,json,os,re,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from common import Bank
PG={}
for m in ('notes_osce','notes_meq'):
    if os.path.exists(f'{D}/{m}.py'): PG.update(__import__(m).PG)
T=lambda x:re.sub(r'<[^>]+>','',x)
BAD=('นอกสไลด์','ถ้าโจทย์','คนนี้','ผู้ป่วยรายนี้','คนไข้รายนี้','รายเดียวกัน','จะถูกถ้าถาม','จะถูกถ้าคำถาม','ในบทนี้','นักศึกษา','ผู้ป่วยนี้')
KEEP=re.compile('และ|หรือ|เพราะ|ซึ่ง|จึง|ไม่|แต่|พร้อม|ร่วม|โดย|ถ้า|เพื่อ|จน|รวมถึง|ส่วน|แม้|ต้อง|ให้|ใช้|มัก|เสี่ยง|ผิว|เห็น|แก้|ทำ|ยา|เป็น|มี|กัน|ปิด|แล้ว|หาย|สาย|คะแนน|เลือด|เรื่อย|จัด|อาจ|อ่าน|ใบ|บอก|ข้อสอบ|กว่าจะ')
JL=[]
def J(a,t):   # ต่อข้อความเติม: คำไทยสั้นที่ขยายคำหน้า = ติดกัน (ไม่มีช่องว่าง) · ขึ้นต้นด้วยคำเชื่อม/ประโยคใหม่ = เว้นวรรค
    if len(T(t))<=26 and T(a)[-1:]!='ๆ' and re.search('[ก-๙]$',T(a)) and re.match('[ก-๙]',t) and not KEEP.match(t): JL.append((T(a)[-28:],t)); return a+t
    return a+' '+t
SP=lambda x:re.sub(r'ๆ((?:</?b>)*)(?=[ก-๙])',r'ๆ\1 ',re.sub('([ก-๙])(<b>)([A-Za-z0-9])',r'\1 \2\3',re.sub('([A-Za-z0-9%])(</b>)([ก-๙])',r'\1\2 \3',x))) if isinstance(x,str) else [SP(y) for y in x] if isinstance(x,list) else {k:SP(v) for k,v in x.items()} if isinstance(x,dict) else x
esc=lambda o:re.sub(r'<(?![a-zA-Z/])','&lt;',o) if isinstance(o,str) else [esc(x) for x in o] if isinstance(o,list) else {k:esc(v) for k,v in o.items()} if isinstance(o,dict) else o
FN='R04 OSCE + MEQ (2)'
def notes(ps):
    o=[]
    for p in ps:
        t,im,hw=PG[p]; o.append(f'<b>หน้า {p}</b> · ตัวพิมพ์: {t}<br>รูปในหน้า: {im}<br>ลายมือ/ไฮไลต์: {hw}')
    return '<br>'.join(o)
TG=dict(interp=(130,185),why=(430,600),wrong=(150,235),trap=(145,190),summary=(560,700),opinion=(160,210),variants=(305,365))
bad=0;tot={}
for tab in ('OSCE','MEQ'):
    B=Bank(tab)
    for f in sorted(glob.glob(f'{D}/{tab.lower()}_q*.py')):
        src=open(f,encoding='utf-8').read(); exec(compile(src,f,'exec'),{'Q':B})
    if not B.Q: continue
    # ฉบับเต็มถึงเป้าความยาว ⭐ (ผู้ใช้ล็อก 78 RoB ข้อ 2): deep_<tab>_*.py → DD[n]=dict(interp,why,wrong=[4 ช้อยผิดตามลำดับที่เขียนใน Q],trap,summary,opinion,variants) แทนช่องเดิม · ช่องที่ให้มาไม่รับ FX
    DD={}
    for f in sorted(glob.glob(f'{D}/deep_{tab.lower()}_*.py')): exec(compile(open(f,encoding='utf-8').read(),f,'exec'),{'DD':DD})
    for n,d in DD.items():
        q=B.Q[n]
        for k,v in d.items():
            if k=='wrong': assert len(v)==4,(tab,n); q['wrong']={c:t for c,t in sorted(zip(q['_ord'],[q['_f'](x) for x in v]))}
            else: q[k]=[q['_f'](x) for x in v] if isinstance(v,list) else q['_f'](v)
    fx=f'{D}/{tab.lower()}_fx.py'   # เติมข้อความให้ช่องที่สั้น: FX[n]={'A'..'E': แทรกก่อน ' — ' · ช่องอื่น: ต่อท้าย · 'v0'/'s0': ต่อท้าย bullet}
    if os.path.exists(fx):
        g={};exec(open(fx,encoding='utf-8').read(),g)
        for n,d in g['FX'].items():
            if n not in B.Q: continue
            q=B.Q[n]
            for k,t in d.items():
                if (dict(v='variants',s='summary').get(k[0]) if k[:2] in('s+','v+') or k[1:].isdigit() else 'wrong' if k[0]=='~' else k) in DD.get(n,{}): continue
                if k[0]=='~':   # '~ต้นข้อความของช้อยผิด' (ห้ามใช้ตัวอักษรช้อย เพราะตำแหน่งสุ่ม) · ปกติแทรกก่อน ' — ' · ลงท้ายคีย์ด้วย > = ต่อท้ายทั้งช้อย
                    end=k[-1]=='>'; hit=[c for c,w in q['wrong'].items() if T(w).startswith(k[1:].rstrip('>'))]; assert len(hit)==1,(tab,n,k,hit); k=hit[0]
                    w=q['wrong'][k];i=-1 if end else w.find(' — ');q['wrong'][k]=J(w[:i],t)+w[i:] if i>0 else J(w,t)
                elif k in('s+','v+'): q['variants' if k[0]=='v' else 'summary']+=t if isinstance(t,list) else [t]
                elif k[0] in 'vs' and k[1:].isdigit(): L=q['variants' if k[0]=='v' else 'summary'];L[int(k[1:])]+=' '+t
                elif k=='why': i=q[k].rfind(' · ในไฟล์');assert i>0,(tab,n);q[k]=q[k][:i]+' '+t+q[k][i:]
                else: q[k]=J(q[k],t)
    # ชั้นเติมถึงเป้า ⭐ ext_<tab>_*.txt: "#n" แล้วตามด้วยบรรทัด i/y/1-4/t/o = ต่อท้ายช่องนั้น (1-4 = ช้อยผิดตามลำดับใน Q แทรกก่อน ' — ' · ส่วนหลัง || ต่อท้ายทั้งช้อย) · s/v = คั่นด้วย | ต่อท้าย bullet ตามลำดับ (เกินจำนวนเดิม = bullet ใหม่) · I/Y/T/O/W1-4/S1../V1.. = เขียนแทนทั้งช่อง
    EX=set()
    for f in sorted(glob.glob(f'{D}/ext_{tab.lower()}_*.txt')):
        for blk in re.split(r'^#(?=\d)',open(f,encoding='utf-8').read(),flags=re.M)[1:]:
            L=blk.strip().split('\n');n=int(L[0]);assert n not in EX and n not in DD,(tab,n);EX.add(n);q=B.Q[n];F=q['_f'];nm=dict(i='interp',t='trap',o='opinion',y='why')
            for l in L[1:]:
                k,t=re.match(r'([A-Z]\d|[a-zA-Z1-4]) ?(.*)',l).groups();t=F(t.strip())
                if not t or k in 'sv' and not t.strip('| '):continue
                if k.lower() in nm:
                    m=nm[k.lower()]
                    if k.isupper():q[m]=t
                    elif k=='y':i=q[m].rfind(' · ในไฟล์');assert i>0,(tab,n);q[m]=q[m][:i]+' '+t+q[m][i:]
                    else:q[m]+=' '+t
                elif k in '1234':
                    c=q['_ord'][int(k)-1];w=q['wrong'][c];p,_,e=t.partition('||');i=w.find(' — ')
                    if p.strip():w=w[:i]+' '+p.strip()+w[i:] if i>0 else w+' '+p.strip()
                    q['wrong'][c]=w+(' '+e.strip() if e.strip() else '')
                elif k in 'sv':
                    Z=q['summary' if k=='s' else 'variants']
                    for j,x in enumerate(t.split('|')):
                        x=x.strip()
                        if x and j<len(Z):Z[j]+=' '+x
                        elif x:Z.append(x)
                elif k[0]=='W':q['wrong'][q['_ord'][int(k[1:])-1]]=t
                elif k[0] in 'SV':q['summary' if k[0]=='S' else 'variants'][int(k[1:])-1]=t
                else:raise SystemExit(f'ext {tab} {n}: {l[:40]}')
    QB=[]
    for n in sorted(B.Q):
        fn=B.Q[n].pop('_f',None);q=SP(esc(B.Q[n]));e=[]
        a=q['ans'];Lx=[len(x) for x in q['opts']]
        if len(set(q['opts']))!=5:e.append('opts')
        if Lx[a]>=max(Lx[i] for i in range(5) if i!=a):e.append(f'ช้อยถูกยาวสุด/เท่า {Lx}')
        if any(re.search(r'[()/]|e\.g\.',x) for x in q['opts']):e.append('ช้อยมีวงเล็บ / หรือ e.g.')
        if re.search(r'\b(lectures?|slides?|class|students?|handout)\b',q['stem']+' '.join(q['opts']),re.I):e.append('stem อ้างแหล่ง')
        blob=json.dumps(q,ensure_ascii=False)
        e+=['คำต้องห้าม '+b for b in BAD if b in blob]
        if re.search(r'ข้อ \d+ ',blob):e.append('อ้างเลขข้อ')
        for c,w in q['wrong'].items():
            if not re.search('จะถูกถ้า|ไม่มีสถานการณ์ใด|ข้อความถูก',w):e.append('wrong '+c+' ไม่มีจะถูกถ้า')
        if not q['why'].rstrip().endswith('</b>'):e.append('why ต้องจบด้วยคำในไฟล์ตัวหนา')
        if not q['guide'] or not q['mnemonic']:e.append('guide/mnemonic')
        for k in [q.get('img')] if isinstance(q.get('img'),str) else q.get('img') or []:
            if not os.path.exists(f'img/{k}.jpg'):e.append('ไม่มีรูป '+k)
        for p in q['pages']:
            if not os.path.exists(f'img/r04_p{p}.jpg'):e.append(f'ไม่มีรูปหน้า {p}')
        if n in DD or n in EX or '-t' in sys.argv:
            z={k:(sum(len(T(x)) for x in q[k]) if isinstance(q[k],list) else len(T(q[k]))) for k in TG if k!='wrong'}
            w=[f'{k} {v} (เป้า {TG[k][0]}–{TG[k][1]})' for k,v in z.items() if not TG[k][0]*.93<=v<=TG[k][1]*1.12]+[f'w{q["_ord"].index(c)+1} {len(T(x))}' for c,x in q['wrong'].items() if not 145<=len(T(x))<=240]
            if w:print(f'  ~ {tab} {n} ห่างเป้า: '+' | '.join(w),flush=True)
            if w and '-t' in sys.argv:e.append('ไม่ถึงเป้าความยาว')
        q.pop('_ord',0);q.pop('_f',0)
        ps=q.pop('pages'); q['notes']=notes(ps); q['kimg']=[f'r04_p{p}' for p in ps]; q['src']=f'{FN} · หน้า {", ".join(map(str,ps))}'; q['_p']=ps
        r=subprocess.run(['node','-e',"const {check,load}=require('./tools/style_gate.js'),O=load();console.log(check(JSON.parse(require('fs').readFileSync(0,'utf8')),'unit').filter(x=>!O.has(x.id)).map(x=>x.f+': '+x.m).join(' · '))"],input=json.dumps(q),capture_output=True,text=True)
        if r.stdout.strip() or r.returncode:e.append(r.stdout.strip() or r.stderr[-200:])
        e+=[f'   ↳ {c} {len(T(w))}: {T(w)[:22]}' for c,w in q['wrong'].items() if len(T(w).replace('&lt;','<').replace('&gt;','>'))<40]
        if '-v' in sys.argv:print(tab,n,'ABCDE'[a],sum(len(T(x)) for x in [q['interp'],q['why'],q['trap'],q['opinion'],*q['wrong'].values(),*q['summary'],*q['variants']]))
        if e:bad+=1;print(f'✗ {tab} {n}: '+' | '.join(e),flush=True)
        QB.append(q)
    order=[q['n'] for q in sorted(QB,key=lambda q:(q['_p'][0],q.get('_k',0),q['n']))]
    for q in QB:q.pop('_p')
    U=dict(id='R04-'+tab,tab=tab,title=FN,short='R04',topic='OSCE / MEQ',src='ไฟล์ OSCE + MEQ (2) 79 หน้า',slideOrd=order,QB=QB)
    if tab=='MEQ':U['tail']=150   # ข้อ 151+ = ชุดข้อมีรูปที่เพิ่มทีหลัง → ต่อท้ายเป็น U251… (ผู้ใช้สั่ง 27 ธ.ค. 2026 17:54) ไม่แทรกกลางลำดับเดิม
    if not bad or "-w" in sys.argv:
        open(f'data_subspe/unit_R04-{tab}.js','w',encoding='utf-8').write(f'/* Unit round แบบเลือกตอบของแท็บ {tab} (tab:"{tab}" = เห็นเฉพาะแท็บนั้น ไม่ขึ้นใน Unit round MCQ) · ผู้ใช้สั่ง 27 ธ.ค. 2026 · แหล่งจริง parts/r04/{tab.lower()}_q*.py → python3 parts/r04/build.py */\nW.UNIT.push('+json.dumps(U,ensure_ascii=False)+');\n')
    d={};[d.__setitem__('ABCDE'[q['ans']],d.get('ABCDE'[q['ans']],0)+1) for q in QB];tot[tab]=(len(QB),d)

if '-j' in sys.argv:[print(a+'|'+t) for a,t in JL]
print(tot,'ผิด',bad);sys.exit(1 if bad else 0)
