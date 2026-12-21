import json,re,os,subprocess
from PIL import Image
I=json.load(open('items.json'));B={r['n']:r for r in I}
R='/home/claude/ac-mdcu/';L='ABCDE'
# web edits: n -> list of (field, old, new)
ED={1:[('o0','At the level of the uterine artery (cardinal ligament)','At the level of the uterine artery')],
16:[('o1','Progestins (POPs/oral progestin)','Progestins')],
20:[('s',' (suspected adenomyosis)','')],
23:[('o2','Hymenectomy (cruciate incision and drainage)','Hymenectomy')],
52:[('o1','Chronic anovulation (ovulatory dysfunction)','Chronic anovulation')],
65:[('o1','Estradiol valerate (short course)','Estradiol valerate')],
68:[('s',' (suspected tubal pregnancy)','')],
81:[('o2','Serum CA-125 (± CA19-9)','Serum CA-125')],
82:[('s',' (image shown)','')],
100:[('o0','Pelvic endometriosis (ruptured endometrioma)','Pelvic endometriosis')],
112:[('o2','Incisional (punch) biopsy','Incisional biopsy')],
125:[('o4','Stimulating adaptive immunity (main role)','Stimulating adaptive immunity')],
159:[('o2','Wide genital hiatus (gh 6 cm)','Wide genital hiatus')]}
EXTRA={82:'recall เดิมมีรูป แต่ไฟล์ไม่ได้ใส่รูปไว้ ลักษณะภาพที่ใช้ตอบอยู่ในโจทย์แล้ว (ground-glass appearance สองข้าง)'}
O='Operative gynecology';AN='Anatomy';U='Uterus & endometrium';M='Menopause';RE='Reproductive endocrinology';IN='Infertility';CO='Contraception';EP='Early pregnancy';OV='Ovary';PP='Pelvic pain & endometriosis';CX='Cervix';V='Vaginitis & STI';PI='PID';VV='Vulva & vagina';PF='Pelvic floor';ET='Ethics & epidemiology';ON='Onco'
T={1:[AN,O],2:[O],3:[O,EP],4:[O],5:[AN,O],6:[AN,O],7:[O,ET],8:[O],9:[O,OV,ON],10:[CX,ET],11:[U,CO],12:[U,RE],13:[U],14:[U],15:[U,CX],16:[U],17:[U],18:[U],19:[U,M],20:[U,PP],21:[U],
22:[RE,VV],23:[RE,VV],24:[RE],25:[M],26:[RE],27:[M],28:[M],29:[RE,U],30:[M],31:[RE],32:[RE],33:[RE,M],34:[RE],35:[RE],36:[M],37:[M],38:[RE,IN],39:[RE],40:[RE,U],41:[M],42:[M],43:[M],44:[RE],45:[RE],
46:[IN],47:[IN],48:[IN],49:[IN,PP],50:[IN],51:[IN],52:[IN],67:[U,ON],68:[EP],69:[EP],70:[EP],71:[EP],
72:[OV,ON],73:[OV],74:[PP,IN,OV],75:[OV,ON],76:[U],77:[U],78:[U],79:[OV],80:[OV],81:[OV,M,ON],82:[OV,PP],83:[OV,PP],84:[OV],85:[OV],
86:[PP,OV],87:[PP],88:[PP],89:[PP],90:[OV,PP],91:[PP,OV],92:[PP],93:[PP],94:[PP],95:[PP],96:[PP],97:[PP,OV],98:[PP],99:[PP],100:[PP,OV],101:[OV,PP],102:[PP],103:[PP,EP],104:[PP],105:[PP],
106:[CX],107:[CX],108:[CX,ON],109:[CX],110:[CX],111:[CX,ON],112:[CX,ON],113:[CX,V],114:[CX],115:[CX],116:[CX],117:[CX,ON],118:[CX],119:[CX],120:[CX],121:[CX,ON],
123:[PI,V],124:[PI],150:[PI,V],151:[VV],145:[VV,V],146:[VV,V],133:[V,M],134:[V,CX],129:[V,CX],152:[CX,ON],153:[U,ON],160:[ET,EP]}
for n in range(53,67): T.setdefault(n,[CO])
for n in range(122,152): T.setdefault(n,[V])
for n in range(154,160): T[n]=[PF]
os.makedirs('pg',exist_ok=True)
if not os.path.exists('pg/p-75.png'): subprocess.run('pdftoppm -r 170 -png src.pdf pg/p',shell=True,check=True)
cache={}
def crop(pg,y,name):
    im=cache.get(pg) or cache.setdefault(pg,Image.open(f'pg/p-{pg:02d}.png').convert('RGB')); s=170/72
    im.crop((int(30*s),max(0,int((y[0]-3)*s)),int(568*s),int((y[1]+4)*s))).save(R+'si/img/'+name+'.jpg',quality=80,optimize=False)
from collections import defaultdict
RO=defaultdict(list);NEWKEY={}
for r in I:
    n=r['n'];st=r['stem'];op=list(r['opts']);adj=[]
    for f,a,b in ED.get(n,[]):
        if f=='s': assert a in st,n; st=st.replace(a,b); adj.append(f'ตัดคำใบ้ “{a.strip()}” ออกจากโจทย์')
        else:
            i=int(f[1]); assert op[i]==a,(n,op[i]); op[i]=b; adj.append(f'ช้อย {L[i]} เดิม “{a}” ตัดเหลือ “{b}” เพื่อไม่ให้ใบ้คำตอบ')
    if EXTRA.get(n): adj.append(EXTRA[n])
    cd=r['code'].replace('SI130-','').replace('-','_').lower(); iq,ik='gq130_'+cd,'gk130_'+cd
    crop(r['qp'],r['qy'],iq);crop(r['ap'],r['ay'],ik)
    rots=defaultdict(list)
    for a,b in r['rot']: rots[a].append(b)
    m=re.search(r'รุ่นพี่(?:ตอบ|ไฮไลต์|วง|กากบาทช้อยส์|วงข้อ)\s*([A-E])\b',r['nt'])
    sh=''
    if m and m[1]!=L[r['ans']] and not re.search(r'seniors',r['warn']): sh=' · ตัวอักษร '+m[1]+' ในบันทึกน่าจะเป็นลำดับช้อยเดิมของ recall เพราะไฟล์เรียงช้อยใหม่'
    notes=(f'ไฟล์ OG441 หน้า {r["qp"]} (โจทย์) — ตัวพิมพ์: <b>{r["n"]}. {r["head"].split(". ",1)[1]}</b> · {r["stem"]} · '+' · '.join(f'{L[i]}. {o}' for i,o in enumerate(r['opts']))
      +f'<br>ไฟล์ OG441 หน้า {r["ap"]} (เฉลย) — ตัวพิมพ์: <b>{L[r["ans"]]}. {r["anst"]}</b> · {r["ex"]} · <b>Why not the others:</b> {r["wn"]} · <b>Topic:</b> {r["topic"]}'
      +(f'<br>หมายเหตุในไฟล์ (⚠ ตัวสีส้ม): <b>{r["warn"]}</b>' if r['warn'] else '')
      +(f'<br>บันทึกท้ายเฉลย (📝 ตัวเทา): <b>{r["nt"]}</b>{sh}' if r['nt'] else '<br>บันทึกท้ายเฉลย: ไม่มี')
      +'<br>ลายมือ/ไฮไลต์: ไม่มี (ไฟล์พิมพ์ทั้งหมด)<br>ที่ปรับในเว็บ: '+(' · '.join(adj) if adj else 'ไม่มี โจทย์และช้อยตรงตามไฟล์'))
    esc=lambda s:re.sub(r'<(?!/?(?:b|br)\b)','&lt;',s)
    for ro,nums in rots.items():
        nums=sorted(map(int,nums)); orig=', '.join(map(str,nums)); RN='Ro'+ro.replace('-','–')
        nt2=notes
        if len(nums)>1: nt2+=f' · ใน rotate นี้ออกซ้ำ 2 ข้อ (#{nums[0]} และ #{nums[1]}) ไฟล์รวมเป็นข้อเดียว'
        if len(rots)>1: nt2+=' · ข้อนี้ออกทั้ง '+' และ '.join('Ro'+x.replace('-','–') for x in rots)+' จึงลงทั้งสองชุด'
        q=dict(page=r['qp'],orig=orig,kimg=[iq,ik],stem=esc(st),gray=esc(f'{r["n"]}. ({r["code"]} · rotate {ro} #{orig}) {r["stem"]} — '+' '.join(f'{L[i]}. {o}' for i,o in enumerate(r['opts']))),opts=op,ans=r['ans'],
          key=esc(f'{L[r["ans"]]} {r["anst"]} (เฉลยในไฟล์ OG441 หน้า {r["ap"]})'+(f' · บันทึก: {r["nt"]}' if r['nt'] else '')),notes=esc(nt2),src=f'OG441_M22 รวมข้อสอบเก่าแยกบท (Summative SI130) · หน้า {r["qp"]} (โจทย์) และหน้า {r["ap"]} (เฉลย)')
        RO[ro].append((nums[0],q)); NEWKEY[f'SI130|{RN}|{orig}']=(n,T[n])
W=R+'si/data_obgyn/'
for i,ro in enumerate(sorted(RO),1):
    RN='Ro'+ro.replace('-','–'); qs=[q for _,q in sorted(RO[ro],key=lambda x:x[0])]
    js=f'(function(){{\n/* SI130 MCQ {RN} — GYN130 (ไฟล์ OG441_M22 รวมข้อสอบเก่าแยกบท, Summative SI130, 75 หน้า ตัวพิมพ์ทั้งหมด) · {len(qs)} ข้อ · orig = เลข # ของ rotate ในไฟล์\n   เฉลยเต็มอยู่ใน parts/explain/si_data_obgyn/zq*.json → explain.js · ลง 21 ธ.ค. 2026 */\nconst R_=o=>Object.assign({{set:"SI130",ro:"{RN}",file:"GYN130",mnemonic:"",guide:"",opinion:""}},o);\nQB.push(\n'
    js+=',\n'.join('R_({'+',\n '.join(f'{k}:{json.dumps(v,ensure_ascii=False)}' for k,v in q.items())+'})' for q in qs)+'\n);\n})();\n'
    open(W+f'data_b{i}.js','w').write(js)
open(W+'tags.js','w').write('/* broad chapter tags (1–3 per question, vocabulary in si/data_obgyn/TAGS_VOCAB.md) — key = set|ro|orig */\nW.TAGS={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v[1],ensure_ascii=False) for k,v in NEWKEY.items())+'\n};\n')
json.dump({k:v[0] for k,v in NEWKEY.items()},open('keymap.json','w'),ensure_ascii=False)
import collections;c=collections.Counter(t for v in NEWKEY.values() for t in v[1]); print(len(NEWKEY),c)
json.dump(c,open('tagc.json','w'))
