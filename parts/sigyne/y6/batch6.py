import json,re,collections,difflib,glob
A=json.load(open('/tmp/all_gy.json'));F=json.load(open('parts/sigyne/y6/families6.json'));E={}
for f in glob.glob('parts/explain/si_data_obgyn/zq*.json'): E.update(json.load(open(f)))
TG=json.loads('{'+re.search(r'W\.TAGS=\{(.*)\};',open('si/data_obgyn/tags.js').read(),re.S)[1]+'}')
N=lambda s:re.sub(r'[^a-z0-9]+',' ',re.sub(r'\([^)]*\)','',s.lower())).strip();SW=set('a an the of is in with and to for has had her she which what on or by at be most woman women shows year old who should done next was are not patient following appropriate management diagnosis cm likely after no been'.split())
W={k:set(N(q['stem']).split())-SW for k,q in A.items()};AN={k:N(q['opts'][q['ans']]) for k,q in A.items()}
for f in F:
    if f['old']: continue
    k=f['main'];c=[]
    for j in E:
        w=len(W[k]&W[j])/max(1,len(W[k]|W[j]));a=difflib.SequenceMatcher(None,AN[k],AN[j]).ratio()
        o=len({N(x) for x in A[k]['opts']}&{N(x) for x in A[j]['opts']})/5
        s=.5*w+.3*a+.2*o
        if s>.42: c.append((round(s,2),j))
    f['near']=[(j,s) for s,j in sorted(c,reverse=True)[:2]]
order=['Contraception','Vaginitis & STI','PID','Cervix','Uterus & endometrium','Reproductive endocrinology','Menopause','Infertility','Early pregnancy','Ovary','Pelvic pain & endometriosis','Pelvic floor','Operative gynecology','Anatomy','Vulva & vagina','Ethics & epidemiology','Onco']
key=lambda f:(order.index(TG[f['main']][0]),AN[f['main']])
new=sorted([f for f in F if not f['old']],key=key);old=sorted([f for f in F if f['old']],key=key)
cost=lambda f:1+.22*len(f['sib'])*(1) if not f['old'] else .25*len(f['sib'])
B={};cur=[];c=0;n=1
for f in new:
    cur.append(f);c+=cost(f)-(.35 if f['near'] and f['near'][0][1]>=.75 else 0)
    if c>=26: B[f'N{n:02d}']=cur;cur=[];c=0;n+=1
if cur: B[f'N{n:02d}']=cur
m=1;cur=[];c=0
for f in old:
    cur.append(f);c+=cost(f)
    if c>=22: B[f'O{m}']=cur;cur=[];c=0;m+=1
if cur: B[f'O{m}']=cur
json.dump(B,open('parts/sigyne/y6/batches6.json','w'),ensure_ascii=False,indent=0)
print({k:(len(v),sum(len(f['sib']) for f in v),sum(bool(f.get('near')) for f in v)) for k,v in B.items()})
