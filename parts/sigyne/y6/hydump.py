# python3 parts/sigyne/y6/hydump.py "<tag>" → ข้อทั้งแท็กแบบยุบข้อเหมือนกัน (1 กลุ่ม = members หลาย key) สำหรับเขียน High-yield · ต้อง dump /tmp/all_gy.json ก่อน
import json,re,sys,difflib
A=json.load(open('/tmp/all_gy.json'));TG=json.loads('{'+re.search(r'W\.TAGS=\{(.*)\};',open('si/data_obgyn/tags.js').read(),re.S)[1]+'}')
t=sys.argv[1];N=lambda s:re.sub(r'[^a-z0-9]+',' ',re.sub(r'\([^)]*\)','',s.lower())).strip();T=lambda s:re.sub(r'<[^>]+>','',s or '')
K=[k for k in A if t in TG.get(k,[])];G=[]
for k in K:
    q=A[k];a=N(q['opts'][q['ans']]);s=N(q['stem'])
    for g in G:
        if g['a']==a and difflib.SequenceMatcher(None,g['s'],s).ratio()>.8: g['k'].append(k);break
    else: G.append(dict(a=a,s=s,k=[k]))
G.sort(key=lambda g:-len({k.rsplit('|',1)[0] for k in g['k']}))
print(f'# {t}: {len(K)} ข้อ · {len(G)} กลุ่มคำถาม · {len({k.rsplit("|",1)[0] for k in K})} rotations')
for i,g in enumerate(G,1):
    k=g['k'][0];q=A[k];print(f'\n== กลุ่ม {i} · {len(g["k"])} ข้อ · tags {", ".join(TG[k])}');print('Q:',T(q['stem'])[:420]);print('ตอบ:',q['opts'][q['ans']],'| ตัวลวง:',' / '.join(o[:45] for j,o in enumerate(q['opts']) if j!=q['ans']))
    print('why:',T(q['why'])[:300]);print('trap:',T(q['trap'])[:130])
    print('ปี:',', '.join(sorted({x[:5] for x in g['k']},reverse=True)),'· key ตัวแทน',k)
