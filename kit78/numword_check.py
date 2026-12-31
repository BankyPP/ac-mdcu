import sys,json,re,glob
sys.path.insert(0,'kit78');from numword import P
W=dict(หนึ่ง=1,สอง=2,สาม=3,สี่=4,ห้า=5,หก=6,เจ็ด=7,แปด=8,เก้า=9,สิบ=10,ยี่สิบ=20)
def flat(x):
    return re.sub('<[^>]+>','',json.dumps(x,ensure_ascii=False))
def run(name,items):
    n=ok=0
    for k,add,orig in items:
        s=flat(add);o=flat(orig)
        for m in P.finditer(s):
            w=m.group(1);n+=1
            nums=[W[x] for x in re.findall('ยี่สิบ|หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ',w)]
            u=re.search('วินาที|นาที|ชั่วโมง|วัน|สัปดาห์|เดือน|ปี|เท่า|เข็ม|กรัม|ลิตร',w)
            u=u.group(0) if u else ''
            if w in o or (nums and u and all(re.search(r'(?<![\d.])%d\s*(?:[–-]\s*\d+\s*)?(?:%s)|[–-]\s*%d\s*%s'%(a,u,a,u),o) for a in nums[:1])):ok+=1;continue
            print(name,k,'|',s[max(0,m.start()-45):m.end()+25])
    print('==',name,n,'จุด ตรงเฉลยเดิม',ok)
def st(dump,d,name):
    A=json.load(open(dump));K=list(A);L=[]
    for f in sorted(glob.glob(f'kit78/src_st/{d}/*.txt')):
        try:D=eval('{'+open(f).read()+'}')
        except Exception as e:print(f,e);continue
        for k,v in D.items():
            kk=K[int(k)] if k.isdigit() else k
            if kk in A:L.append((f'@{k}',v,A[kk]))
    run(name,L)
st('/home/claude/stped.json','data_ped','PED');st('/home/claude/st.json','si_data_obgyn','SIst')

A=json.load(open('/home/claude/si.json'));L=[]
for f in sorted(glob.glob('kit78/src_len/SI*.py')):
    ns={}
    try:exec(open(f).read(),ns)
    except BaseException as e:print(f,type(e).__name__,str(e)[:60]);continue
    KK=ns.get('K','')
    for nm,o in ns.items():
        if isinstance(o,dict) and not nm.startswith('__'):
            for k,v in o.items():
                kk=k if k in A else KK+str(k) if KK+str(k) in A else None
                if kk:L.append((kk,v,A[kk]))
print(len(L));run('SI-MCQ',L)
