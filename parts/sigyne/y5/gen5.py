# สร้าง si/data_obgyn/data_b8+ (SI128, 129, 131, 132, 133) จาก <ปี>/items.json · รันจาก /home/claude/w/p : python3 gen5.py [--img]
import json,re,os,sys,glob,collections
from rot import rots
from ov133 import OV,NEW
from PIL import Image,ImageChops
import pymupdf as fitz
R='/home/claude/ac-mdcu/';P=R+'parts/sigyne/y5/';W=R+'si/data_obgyn/';IM=R+'si/img/';L='ABCDEF';DO='--img' in sys.argv
UP='/mnt/user-data/uploads/'
FN={'128':'OG441_M20 รวมข้อสอบเก่าแยกบท (Summative SI128)','129':'OG441_M21 รวมข้อสอบเก่าแยกบท (Summative SI129)','131':'OG441_M23 รวมข้อสอบเก่าแยกบท (Summative SI131)','132':'OG441_M24 รวมข้อสอบเก่าแยกบท (Summative SI132)','133':'OG441_M25 รวมข้อสอบเก่าแยกบท (Summative SI133)'}
KEEP={('128',30),('128',159),('128',157),('128',3),('132',2),('132',172),('129',43),('129',75),('129',85),('129',9),('131',9),('131',111),('132',25),('132',137)}
O='Operative gynecology';AN='Anatomy';U='Uterus & endometrium';M='Menopause';RE='Reproductive endocrinology';IN='Infertility';CO='Contraception';EP='Early pregnancy';OVY='Ovary';PP='Pelvic pain & endometriosis';CX='Cervix';V='Vaginitis & STI';PI='PID';VV='Vulva & vagina';PF='Pelvic floor';ET='Ethics & epidemiology';ON='Onco'
def tags(r):
    g=int(re.search(r'-G(\d+)-',r['code'])[1]); s=(r['stem']+' '+r['anst']+' '+r['topic']).lower(); h=lambda x:re.search(x,s); T=[]
    if g==1:
        if h(r'ureter|ligament|artery|nerve|anatom'): T.append(AN)
        if h(r'pap |pv\)|pv exam|speculum|pelvic exam'): T.append(CX if h('pap ') else VV)
        if h(r'consent|photograph|certificate|confiden|counsel'): T.append(ET)
        if not T or h(r'surg|operat|hysterectomy|incision|laparo'): T.append(O)
    elif g==2:
        T=[U]
        if h('menopaus'): T.append(M)
        if h(r'cancer|carcinoma|atypi|\bein\b'): T.append(ON)
        if h(r'dmpa|\bcocs?\b|contracept'): T.append(CO)
    elif g==3:
        T=[M] if h(r'menopaus|vasomotor|hormone therapy|\bmht\b|\bhrt\b|hot flush|atroph') else [RE]
        if h('hymen|septum|atrophic vag'): T.append(VV)
        if h('insufficiency|poi') and M not in T: T.append(M)
    elif g in(4,5,6,12): T=[{4:IN,5:CO,6:EP,12:PF}[g]]
    elif g==7:
        T=[U] if h('myoma|leiomyoma|fibroid') else [OVY]
        if h('endometrio|ground.glass'): T.append(PP)
        if h('cancer|carcinoma|malignan|dysgerminoma|ca-125|tumou?r marker|krukenberg'): T.append(ON)
    elif g==8:
        T=[PP]
        if h('cyst|torsion|luteum|dermoid'): T.append(OVY)
        if h(r'\bpid\b|inflammatory'): T.append(PI)
        if h('ectopic'): T.append(EP)
    elif g==9:
        T=[CX]
        if h('cancer|carcinoma|invasive|invasion'): T.append(ON)
    elif g==10:
        T=[V]
        if h(r'\bpid\b|pelvic inflammatory|fitz|tubo-ovarian|salpingitis'): T=[PI,V]
        if h('bartholin|vulva|labia|wart|condyloma'): T.append(VV)
        if h('cervicitis|strawberry'): T.append(CX)
    elif g==11:
        if h('cervi'): T.append(CX)
        if h('endometri'): T.append(U)
        if h('ovar|granulosa|germ cell|dysgerm'): T.append(OVY)
        T.append(ON)
    elif g==13:
        T=[ET]
        if h('hpv'): T.append(CX)
        if h('abortion|ectopic|pregnan'): T.append(EP)
    return list(dict.fromkeys(T))[:3]
DOC={};cache={}
def doc(s):
    if s not in DOC: DOC[s]=fitz.open(glob.glob(UP+s+'-*')[0])
    return DOC[s]
def pg(s,p):
    if (s,p) not in cache:
        if len(cache)>6: cache.clear()
        px=doc(s)[p-1].get_pixmap(dpi=130); cache[(s,p)]=Image.frombytes('RGB',(px.width,px.height),px.samples)
    return cache[(s,p)]
def trim(im):
    bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>12 else 0).getbbox()
    return im.crop((max(0,bb[0]-8),max(0,bb[1]-8),min(im.width,bb[2]+8),min(im.height,bb[3]+8))) if bb else im
def crop(name,segs,s):
    if not DO and os.path.exists(IM+name+'.jpg'): return name
    k=130/72;A=[]
    for p,a,b in segs:
        im=pg(s,p); A.append(trim(im.crop((0,max(0,int(a*k)),im.width,min(im.height,int(b*k))))))
    S=Image.new('RGB',(max(i.width for i in A),sum(i.height for i in A)),'white'); y=0
    for i in A: S.paste(i,(0,y)); y+=i.height
    S.save(IM+name+'.jpg',quality=72); return name
SRC={'128':'2f3970e7','129':'75a839ba','131':'aa3a7844','132':'d1b25f31','133':'19ee508c'}
ROWS=json.load(open(P+'rows.json'))
KSRC={'401':'697465b0','402':'98e0cc15','403':'6832553b','404':'f208b021','406':'6a0da9c2','407':'d5957852','408':'a3a5515e'}
KP={'402':{n:[n+1] for n in range(1,35)},'403':{1:[2],2:[3],3:[4],4:[5,6],5:[7],6:[8],7:[9],8:[10],9:[11],10:[12],11:[13],12:[14],13:[15,16],14:[17]},'407':{n:[n+1] for n in range(1,21)}}
KP['407'].update({21:[22,23],22:[24],23:[25,26],31:[34,35]}); KP['407'].update({n:[n+3] for n in range(24,31)}); KP['407'].update({n:[n+4] for n in range(32,46)})
def kpos(ro,n):
    if ro in KP: return [(p,0,9999) for p in KP[ro][n]]
    return ROWS['k'+ro][str(n)] if 'k'+ro in ROWS else None
CXP=('gp133_cx',10,(113,440,271,557))
PIC={('402','8'):CXP,('404','1'):CXP,('402','11'):('gp133_tv',11,(113,80,380,326)),('403','4'):('gp133_popq',18,(114,258,262,356)),('404','7'):('gp133_polyp',23,(74,74,356,286)),('406','8'):('gp133_prolapse',32,(113,526,262,635)),('406','12'):('gp133_cyst',33,(113,277,308,423))}
def pic(name,p,b):
    if DO or not os.path.exists(IM+name+'.jpg'):
        px=doc('024aef94')[p-1].get_pixmap(dpi=220,clip=fitz.Rect(*b)); Image.frombytes('RGB',(px.width,px.height),px.samples).save(IM+name+'.jpg',quality=82)
    return name
def pic2(name,s,p,b):
    if DO or not os.path.exists(IM+name+'.jpg'):
        px=doc(s)[p-1].get_pixmap(dpi=220,clip=b); Image.frombytes('RGB',(px.width,px.height),px.samples).save(IM+name+'.jpg',quality=82)
    return name
TR={}
for f in sorted(glob.glob(P+'n133_*.json')): TR.update(json.load(open(f)))
esc=lambda s:re.sub(r'<(?!/?(?:b|br|i)\b)','&lt;',s)
OUT={};TAG={};KM={};XC=collections.Counter()
def lab(b):
    if b.isdigit(): return b
    m=re.match(r'Part (\d+) (\w+)',b); return f'P{m[1]}-{m[2]}' if m else 'X'
def head133(ro,n,t):
    s=f'ไฟล์แยก rotate (โจทย์ Ro{ro} ลำดับ {n}): {t.get("rec","")}<br>'
    return s+(f'ไฟล์ Key {ro} (ลำดับ {n}): {t["key"]}<br>' if t.get('key') else 'ไฟล์ Key: ไม่มีเฉลยของลำดับนี้<br>')
def add(y,ro,nums,r):
    c=r['code'].lower().replace('si','').replace('-','_');s=SRC[y];st=r['stem'];op=list(r['opts']);a=r['ans'];adj=[]
    for i,x in enumerate(op):
        m=re.match(r'^(.*\S)\s*\(([^()]*)\)$',x)
        if m and i==a and (y,r['n']) not in KEEP and sum(bool(re.search(r'\(.*\)',z)) for z in op)==1:
            op[i]=m[1]; adj.append(f'ช้อย {L[i]} เดิม “{x}” ตัดเหลือ “{m[1]}” เพื่อไม่ให้ใบ้คำตอบ')
    RN='Ro'+ro.replace('-','–');lb=list(dict.fromkeys(lab(b) for b in nums))
    if lb==['X']: XC[(y,ro)]+=1; lb=[f'X{XC[(y,ro)]}']
    orig=', '.join(x for x in lb if x!='X'); key=f'SI{y}|{RN}|{orig}'
    kimg=[crop('gq'+c,[(r['qp'],r['qy'][0]-3,r['qy'][1]+4)],s),crop('gk'+c,[(r['ap'],r['ay'][0]-3,r['ay'][1]+4)],s)]
    notes=(f'ไฟล์รวมแยกบท หน้า {r["qp"]} (โจทย์) — ตัวพิมพ์: <b>{r["head"]}</b> · {r["stem"]} · '+' · '.join(f'{L[i]}. {x}' for i,x in enumerate(r['opts']))
      +f'<br>ไฟล์รวมแยกบท หน้า {r["ap"]} (เฉลย) — ตัวพิมพ์: <b>{L[r["ans"]]}. {r["anst"]}</b> · {r["ex"]} · <b>Why not the others:</b> {r["wn"]} · <b>Topic:</b> {r["topic"]}'
      +(f'<br>หมายเหตุในไฟล์ (⚠): <b>{r["warn"]}</b>' if r['warn'] else '')+(f'<br>บันทึกท้ายเฉลย (📝): <b>{r["nt"]}</b>' if r['nt'] else '<br>บันทึกท้ายเฉลย: ไม่มี'))
    src=f'{FN[y]} · หน้า {r["qp"]} (โจทย์) และหน้า {r["ap"]} (เฉลย)'; img=None
    if y=='133':
        k=(ro,nums[0]);v=OV.get(k);n=int(nums[0])
        if v:
            st=v.get('stem',st)
            if 'opts' in v: op,a,adj=v['opts'],v['ans'],[]
            adj.append('คำตอบเปลี่ยนจาก Methotrexate (ไฟล์รวมแยกบท) เป็น Laparoscopy ตาม flowchart ศิริราชและคีย์รุ่นพี่' if k==('408','20') else 'ใช้ถ้อยคำและช้อยตามที่ rotate นี้จดไว้ในไฟล์แยก rotate (ไฟล์รวมแยกบทปรับโจทย์ให้เหมือนปีอื่น)')
        kimg.append(crop(f'gr133_{ro}_{n:02d}',ROWS['q'+ro][str(n)],'024aef94')); kp=kpos(ro,n)
        if kp: kimg.append(crop(f'gs133_{ro}_{n:02d}',kp,KSRC[ro]))
        if key in TR: notes=head133(ro,n,TR[key])+notes
        src+=f' · ไฟล์รวม Summative133 แยก rotate {ro} ลำดับ {n}'+(f' · Key {ro}' if kp else '')
        if k in PIC: img=[pic(*PIC[k])]
    if y!='133':   # รูปโจทย์ที่ฝังในไฟล์รวมแยกบท
        pgx=doc(s)[r['qp']-1]
        for im in pgx.get_images():
            for b in pgx.get_image_rects(im[0]):
                if b.width>100 and r['qy'][0]-5<=b.y0<=r['qy'][1]+5: img=[pic2('gp'+c,s,r['qp'],b)]
    q=dict(page=r['qp'],orig=orig,kimg=kimg)
    if img: q['img']=img
    q.update(stem=esc(st),gray=esc(f'({r["code"]} · {r["head"].split("·",1)[1].strip()}) {r["stem"]} — '+' '.join(f'{L[i]}. {x}' for i,x in enumerate(r['opts']))),opts=[esc(x) for x in op],ans=a,
      key=esc(f'{L[r["ans"]]} {r["anst"]} (เฉลยในไฟล์รวมแยกบท)'+(f' · บันทึก: {r["nt"]}' if r['nt'] else '')),notes=esc(notes+'<br>ที่ปรับในเว็บ: '+(' · '.join(adj) if adj else 'ไม่มี โจทย์และช้อยตรงตามไฟล์')),src=src)
    assert key not in KM,key
    OUT.setdefault((y,RN),[]).append(q); TAG[key]=tags(r); KM[key]=r['code']
for y in '133 132 131 129 128'.split():
    for r in json.load(open(f'{y}/items.json')):
        d=collections.OrderedDict()
        for a,b in rots(r['head']): d.setdefault(a,[]).append(b)
        for ro,nums in d.items():
            for g in ([[x] for x in nums] if y=='133' else [nums]): add(y,ro,g,r)
for (ro,n),v in NEW.items():
    key=f'SI133|Ro{ro}|{n}';t=TR.get(key,{});i=int(n);kp=[(31,0,9999)] if ro=='402' else kpos(ro,i)
    ks=[crop(f'gr133_{ro}_{i:02d}',ROWS['q'+ro][n],'024aef94'),crop(f'gs133_{ro}_{i:02d}',kp,KSRC[ro])]
    OUT[('133','Ro'+ro)].append(dict(page=ROWS['q'+ro][n][0][0],orig=n,kimg=ks,stem=v['stem'],gray=v['nt'],opts=v['opts'],ans=v['ans'],key=v['nt'],notes=esc(head133(ro,n,t)+'ที่ปรับในเว็บ: '+v['nt']),src=f'ไฟล์รวม Summative133 แยก rotate {ro} ลำดับ {n} · Key {ro}')); TAG[key]=v['tag']; KM[key]='NEW'
def sk(q):
    m=re.match(r'(X|P)?(\d+)(?:-(\d+))?',q['orig']); return ({None:0,'P':0,'X':1}[m[1]],int(m[2]),int(m[3] or 0))
ONLY=os.environ.get('YEARS');[os.remove(f) for f in glob.glob(W+'data_b*.js') if int(re.sub(r'\D','',os.path.basename(f)))>=8]
for bn,(y,RN) in enumerate(sorted(OUT),8):
    if ONLY and y not in ONLY.split(','): continue
    qs=sorted(OUT[(y,RN)],key=sk)
    js=f'(function(){{\n/* SI{y} MCQ {RN} — GYN{y} · {len(qs)} ข้อ · สร้างด้วย parts/sigyne/y5/gen5.py (ห้ามแก้มือ) · เฉลยเต็ม: parts/explain/si_data_obgyn → explain.js · ลง 23 ธ.ค. 2026 */\nconst R_=o=>Object.assign({{set:"SI{y}",ro:"{RN}",file:"GYN{y}",mnemonic:"",guide:"",opinion:""}},o);\nQB.push(\n'
    js+=',\n'.join('R_({'+',\n '.join(f'{k}:{json.dumps(v,ensure_ascii=False)}' for k,v in q.items())+'})' for q in qs)+'\n);\n})();\n'
    open(W+f'data_b{bn}.js','w').write(js); print(f'data_b{bn}.js',f'SI{y} {RN}',len(qs))
t=open(W+'tags.js').read(); old={k:v for k,v in json.loads('{'+re.search(r'W\.TAGS=\{(.*)\};',t,re.S)[1]+'}').items() if k.startswith('SI130|')}; old.update(TAG)
if os.path.exists(P+'tagfix.json'): old.update(json.load(open(P+'tagfix.json')))
open(W+'tags.js','w').write('/* broad chapter tags (1–3 per question, vocabulary in si/data_obgyn/TAGS_VOCAB.md) — key = set|ro|orig */\nW.TAGS={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in old.items())+'\n};\n')
json.dump(KM,open(P+'keymap5.json','w'),ensure_ascii=False,indent=0)
print(len(TAG),collections.Counter(t for v in TAG.values() for t in v)); print('no tag',[k for k,v in TAG.items() if not v])
