# สร้าง si/data_obgyn/data_b41+ (SI134, 127, 126, 125, 124) · python3 parts/sigyne/y6/gen6.py [--img] · ต้นทาง /home/claude/w/p/<ปี>/{src.pdf,items.json} + /tmp/g/*.pdf (SI134)
import json,re,os,sys,glob,collections
import pymupdf
from PIL import Image,ImageChops,ImageDraw
H=os.path.dirname(os.path.abspath(__file__))+'/';R=H+'../../../';sys.path.insert(0,H)
from s134 import Q as Q134;from rows6 import find;from txt6 import text
s5=open(H+'../y5/gen5.py').read();exec(s5[s5.index("O='Operative"):s5.index('DOC={}')])
W=R+'si/data_obgyn/';IM=R+'si/img/';L='ABCDEF';DO='--img' in sys.argv;WP='/home/claude/w/p/';G='/tmp/g/'
FN={'124':'OG441_M26 รวมข้อสอบเก่าแยกบท (รวม Summative124)','125':'OG441_M17 รวมข้อสอบเก่าแยกบท (รวม Summative125)','126':'OG441_M18 รวมข้อสอบเก่าแยกบท (รวม Summative126)','127':'OG441_M19 รวมข้อสอบเก่าแยกบท (รวม Summative127)'}
KEEP={('126',180),('125',42),('127',188)}
STEM={('126',11):('A 28-year-old has had hypermenorrhea for 1 year. Ultrasound shows a 10-week-size myomatous uterus. FBS is 230 mg/dL and Hct 25%. What is the most appropriate management?','ตัดวงเล็บ “(parity not stated)” ออกจากโจทย์'),
 ('126',54):('What is the most common female factor causing infertility?','โจทย์ในไฟล์เขียนว่า “was keyed as … in this course” ปรับเป็นคำถามปกติ'),
 ('126',79):('Which method does NOT prevent fertilization but acts mainly after fertilization?','โจทย์ในไฟล์เขียนว่า “was keyed as NOT preventing fertilization” ปรับเป็นคำถามปกติ'),
 ('127',57):('Which method does NOT prevent fertilization but acts mainly after fertilization?','โจทย์ในไฟล์เขียนว่า “was keyed as NOT preventing fertilization” ปรับเป็นคำถามปกติ'),
 ('127',6):('Ureteric injury is suspected after a gynecologic operation. Which investigation should be done?','ตัดวงเล็บ “(similar to an older exam)” ออกจากโจทย์'),
 ('124',32):('A 32-year-old with 2 years of infertility has a 5-cm left endometrioma with pelvic pain. Semen analysis and the other tube are normal. What is the most appropriate management?','โจทย์ในไฟล์เขียนว่า “was the expected answer in this exam” ปรับเป็นคำถามปกติ')}
STEM[('125',52)]=STEM[('124',32)]
DOC={};cache={}
NAMES={'Fon','Mook','Phum','Petch','Beam','TK','Mos','Pun','Ploy'}
def doc(s):
    if s not in DOC: DOC[s]=pymupdf.open(s)
    return DOC[s]
def pg(s,p):
    if (s,p) not in cache:
        if len(cache)>6: cache.clear()
        P=doc(s)[p-1];z=130/72*min(1,612/P.rect.width);px=P.get_pixmap(matrix=pymupdf.Matrix(z,z));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
        if 'K404' in s:
            for b in P.get_text('dict')['blocks']:
                for l in b.get('lines',[]):
                    for sp in l['spans']:
                        if sp['text'].strip() in NAMES: ImageDraw.Draw(im).rectangle([v*z for v in sp['bbox']],fill='white')
        cache[(s,p)]=(im,z)
    return cache[(s,p)]
def trim(im):
    bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>12 else 0).getbbox()
    return im.crop((max(0,bb[0]-8),max(0,bb[1]-8),min(im.width,bb[2]+8),min(im.height,bb[3]+8))) if bb else None
def crop(name,segs,s,q=70):
    if not DO and os.path.exists(IM+name+'.jpg'): return name
    A=[]
    for p,a,b in segs:
        im,z=pg(s,p);c=trim(im.crop((0,max(0,int(a*z)),im.width,min(im.height,int(b*z)))))
        if c and c.height>14: A.append(c)
    S=Image.new('RGB',(max(i.width for i in A),sum(i.height for i in A)),'white');y=0
    for i in A: S.paste(i,(0,y));y+=i.height
    S.save(IM+name+'.jpg',quality=q);return name
def pic(name,s,p,b):
    if DO or not os.path.exists(IM+name+'.jpg'):
        px=doc(s)[p-1].get_pixmap(dpi=200,clip=b);Image.frombytes('RGB',(px.width,px.height),px.samples).save(IM+name+'.jpg',quality=82)
    return name
esc=lambda s:re.sub(r'<(?!/?(?:b|br|i)\b)','&lt;',s)
TR={}
for f in sorted(glob.glob(H+'n134_*.json')): TR.update(json.load(open(f)))
OUT={};TAG={};KM={};XC=collections.Counter()
def rots(h):  # → [(ro, label, note)]
    s=re.sub(r'\banswer\b','',re.split(r'Repeat|≈|UPDATED',h)[0].split('rotate',1)[1]).strip()
    s=re.sub(r'#(\d+)-(\d+)',r'#\1–\2',s);out=[]
    for t in re.split(r',\s*',s):
        t=t.strip(' →')
        if not t: continue
        if t.startswith('Pool'): out.append(('Pool',re.search(r'#([\d–]+)',t)[1] if '#' in t else 'X',t));continue
        m=re.match(r'Set p\.(14-15|50-55) #(\d+)',t)
        if m: out.append(('405-406' if m[1]=='14-15' else '411-412',m[2],t));continue
        m=re.match(r'(\d{3}-\d{3})?\s*(?:\((handwritten|typed)\))?\s*(?:#(\d+))?',t)
        ro=m[1] or out[-1][0]
        n=m[3];lab=({'handwritten':'H','typed':'T'}.get(m[2],'')+n) if n else 'X'
        out.append((ro,lab,t))
    return out
def add(y,ro,labs,notes_ro,r):
    s=WP+y+'/src.pdf';c=r['code'].lower().replace('si','').replace('-','_');st=r['stem'];op=list(r['opts']);a=r['ans'];adj=[]
    if (y,r['n']) in STEM: st,t=STEM[(y,r['n'])];adj.append(t)
    for i,x in enumerate(op):
        m=re.match(r'^(.*\S)\s*\(([^()]*)\)$',x)
        if m and i==a and (y,r['n']) not in KEEP and sum(bool(re.search(r'\(.*\)',z)) for z in op)==1:
            op[i]=m[1];adj.append(f'ช้อย {L[i]} เดิม “{x}” ตัดเหลือ “{m[1]}” เพื่อไม่ให้ใบ้คำตอบ')
    RN='RoX' if ro=='Pool' else 'Ro'+ro.replace('-','–');lb=list(dict.fromkeys(labs))
    if lb==['X']: XC[(y,ro)]+=1;lb=[f'X{XC[(y,ro)]}']
    orig=', '.join(x for x in lb if x!='X');key=f'SI{y}|{RN}|{orig}'
    if key in KM: orig+='b';key+='b'
    kimg=[crop('gq'+c,[(r['qp'],r['qy'][0]-3,r['qy'][1]+4)],s),crop('gk'+c,[(r['ap'],r['ay'][0]-3,r['ay'][1]+4)],s)]
    if ro=='Pool': adj.append('ข้อนี้มาจาก Pool ข้อสอบของรุ่นพี่ SI124–126 ที่ไม่บอก rotation จึงลงเป็น SI126 RoX')
    if any('Set p.' in t for t in notes_ro): adj.append(f'ไฟล์ต้นทางไม่ได้ระบุ rotation (Set {", ".join(re.findall(r"p[.][0-9]+-[0-9]+"," ".join(notes_ro)))}) ผู้ทำไฟล์สันนิษฐานว่าเป็น {ro}')
    if any(x[0] in 'HT' for x in lb): adj.append('H = ฉบับลายมือ · T = ฉบับพิมพ์ ของ rotation 417–418')
    notes=(f'ไฟล์รวมแยกบท หน้า {r["qp"]} (โจทย์) — ตัวพิมพ์: <b>{r["head"]}</b> · {r["stem"]} · '+' · '.join(f'{L[i]}. {x}' for i,x in enumerate(r['opts']))
      +f'<br>ไฟล์รวมแยกบท หน้า {r["ap"]} (เฉลย) — ตัวพิมพ์: <b>{L[r["ans"]]}. {r["anst"]}</b> · {r["ex"]} · <b>Why not the others:</b> {r["wn"]} · <b>Topic:</b> {r["topic"]}'
      +(f'<br>หมายเหตุในไฟล์ (⚠): <b>{r["warn"]}</b>' if r['warn'] else '')+(f'<br>บันทึกท้ายเฉลย (📝): <b>{r["nt"]}</b>' if r['nt'] else '<br>บันทึกท้ายเฉลย: ไม่มี'))
    q=dict(page=r['qp'],orig=orig,kimg=kimg);P=doc(s)[r['qp']-1]
    for im in P.get_images():
        for b in P.get_image_rects(im[0]):
            if b.width>100 and r['qy'][0]-5<=b.y0<=r['qy'][1]+5: q['img']=[pic('gp'+c,s,r['qp'],b)]
    q.update(stem=esc(st),gray=esc(f'({r["code"]} · {r["head"].split("·",1)[1].strip()}) {r["stem"]} — '+' '.join(f'{L[i]}. {x}' for i,x in enumerate(r['opts']))),opts=[esc(x) for x in op],ans=a,
      key=esc(f'{L[r["ans"]]} {r["anst"]} (เฉลยในไฟล์รวมแยกบท)'+(f' · บันทึก: {r["nt"]}' if r['nt'] else '')),notes=esc(notes+'<br>ที่ปรับในเว็บ: '+(' · '.join(adj) if adj else 'ไม่มี โจทย์และช้อยตรงตามไฟล์')),src=f'{FN[y]} · หน้า {r["qp"]} (โจทย์) และหน้า {r["ap"]} (เฉลย)')
    assert key not in KM,key
    OUT.setdefault((y,RN),[]).append(q);TAG[key]=tags(r);KM[key]=r['code']
for y in '127 126 125 124'.split():
    for r in json.load(open(WP+y+'/items.json')):
        d=collections.OrderedDict()
        for ro,lab,t in rots(r['head']): d.setdefault(ro,[]).append((lab,t))
        if len(d)>1: d.pop('Pool',None)
        for ro,v in d.items(): add(y,ro,[x for x,_ in v],[t for _,t in v],r)
# ---------- SI134
N1=list(range(1,23))+[25,32,36,37,38,39,43,45,50];B=lambda f,p,n,x=100,end=None,lab=None:(G+f+'.pdf',find(f,p,n,x,end,lab))
n44=list(range(1,45));n50=list(range(1,51));n43=list(range(1,44))
SQ={'401':[B('Q134',range(1,7),N1,95,'ข้อสอบ SEQs'),B('Q134',range(8,14),range(1,51),95)],'402':[B('Q134',range(14,21),n44,95,'ข้อสอบ SEQs')],'403':[B('Q134',range(25,30),n44,100,'ข.?อสอบ SEQs|สอบ SEQs')],'404':[B('Q134',range(31,40),n50,100,'ข้อสอบ SEQs')],'408':[B('Q134',range(48,55),n43,100,'ข้อสอบ SEQs')]}
s404=list(range(13,25))+list(range(13,51))
SK={'401':[],'402':[B('K402',range(1,7),n44,95,'^SEQ')],'403':[B('K403',range(2,7),n44,100,'สอบ SEQs'),B('K134',range(1,7),n44,100,'สอบ SEQs')],'404':[(G+'K404.pdf',{n:[[n+1,0,810]] for n in n50}),B('S404',range(11,20),s404,100,'^MEQ',n50)],'408':[B('K134',range(37,45),n43,100,'ข้อสอบ SEQs')]}
KN={'402':['Key 402'],'403':['Key 403','Key 134 รวม'],'404':['Key 404 เฉลยละเอียด','เฉลยแนว Sum 404'],'408':['Key 134 รวม']}
D=pymupdf.open(G+'Q134.pdf')
def big(p):
    return [r for im in D[p-1].get_images() for r in D[p-1].get_image_rects(im[0]) if im[2]!=2000][0]
PIC={('402',22):17,('403',38):28,('404',27):36,('408',10):50}
for q0 in Q134:
    ro,n=q0['ro'],q0['n'];key=f'SI134|Ro{ro}|{n}';ks=[];np=[]
    for i,(f,rows) in enumerate(SQ[ro]): ks.append(crop(f'gr134_{ro}_{n:02d}'+'ab'[i]*(i>0),rows[n],f))
    pq=SQ[ro][0][1][n][0][0]
    for i,(f,rows) in enumerate(SK[ro]): ks.append(crop(f'gs134_{ro}_{n:02d}'+'ab'[i]*(i>0),rows[n],f))
    ex=TR.get(key,{});t=dict(rec=' · <b>ฉบับจดสด:</b> '.join(text(f,rows[n],340 if ro in('401','402') else None) for f,rows in SQ[ro])+(' · '+ex['rec'] if ex.get('rec') else ''),key='<br>'.join(f'<b>{KN[ro][i]}:</b> '+text(f,rows[n])+(' · '+ex[f'k{i+1}'] if ex.get(f'k{i+1}') else '') for i,(f,rows) in enumerate(SK[ro])))
    q=dict(page=pq,orig=str(n),kimg=ks)
    if (ro,n) in PIC: q['img']=[pic(f'gp134_{ro}_{n}',G+'Q134.pdf',PIC[(ro,n)],big(PIC[(ro,n)]))]
    kk=(' · '.join(KN[ro]) if ro in KN else '')
    q.update(stem=esc(q0['stem']),gray=esc(re.sub(r'<[^>]+>','',t.get('rec','')) or q0['stem']),opts=[esc(x) for x in q0['opts']],ans=q0['ans'],
      key=esc(re.sub(r'<(?!/?b>)[^>]+>',' · ',t.get('key') or ('ไม่มีเฉลยในไฟล์ (เฉลยโดย Claude)' if ro=='401' else 'ดูรูปเฉลยในไฟล์ '+kk))),
      notes=esc(f'ไฟล์ข้อสอบรวม SI134 (โจทย์ Ro{ro} ลำดับ {n}): {t.get("rec","")}<br>'+(f'ไฟล์เฉลย ลำดับ {n} — {t.get("key","")}<br>' if ro!='401' else 'ไฟล์เฉลย: Ro401 ไม่มีเฉลยในไฟล์ที่ได้มา<br>')+'ที่ปรับในเว็บ: '+(q0['adj'] or 'ไม่มี โจทย์และช้อยตรงตามไฟล์')),
      src=f'Summative Gyne Yr.4 SI134 · Rotation {ro} ลำดับ {n}'+(f' · {kk}' if kk else ''))
    assert key not in KM,key
    OUT.setdefault(('134','Ro'+ro),[]).append(q);TAG[key]=q0['tag'];KM[key]='SI134'
def sk(q):
    m=re.match(r'([XHT]?)(\d+)',q['orig']);return ({'':0,'T':1,'H':2,'X':3}[m[1]],int(m[2]),q['orig'])
[os.remove(f) for f in glob.glob(W+'data_b*.js') if int(re.sub(r'\D','',os.path.basename(f)))>=41]
for bn,(y,RN) in enumerate(sorted(OUT,key=lambda k:(-int(k[0]),k[1])),41):
    qs=sorted(OUT[(y,RN)],key=sk)
    js=f'(function(){{\n/* SI{y} MCQ {RN} — GYN{y} · {len(qs)} ข้อ · สร้างด้วย parts/sigyne/y6/gen6.py (ห้ามแก้มือ) · เฉลยเต็ม: parts/explain/si_data_obgyn → explain.js · ลง 24 ธ.ค. 2026 */\nconst R_=o=>Object.assign({{set:"SI{y}",ro:"{RN}",file:"GYN{y}",mnemonic:"",guide:"",opinion:""}},o);\nQB.push(\n'
    js+=',\n'.join('R_({'+',\n '.join(f'{k}:{json.dumps(v,ensure_ascii=False)}' for k,v in q.items())+'})' for q in qs)+'\n);\n})();\n'
    open(W+f'data_b{bn}.js','w').write(js);print(f'data_b{bn}.js',f'SI{y} {RN}',len(qs))
t=open(W+'tags.js').read();old={k:v for k,v in json.loads('{'+re.search(r'W\.TAGS=\{(.*)\};',t,re.S)[1]+'}').items() if not re.match(r'SI(124|125|126|127|134)\|',k)};old.update(TAG)
if os.path.exists(H+'tagfix.json'): old.update(json.load(open(H+'tagfix.json')))
open(W+'tags.js','w').write('/* broad chapter tags (1–3 per question, vocabulary in si/data_obgyn/TAGS_VOCAB.md) — key = set|ro|orig */\nW.TAGS={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in old.items())+'\n};\n')
json.dump(KM,open(H+'keymap6.json','w'),ensure_ascii=False,indent=0)
print(len(KM),'no tag',[k for k,v in TAG.items() if not v],collections.Counter(k.split('|')[0] for k in KM))
