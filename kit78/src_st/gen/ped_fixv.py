import sys,glob,json,re
sys.path.insert(0,'/home/claude/ac-mdcu/kit78/src_st/gen');from ped_v import V
A=json.load(open('/home/claude/stped.json'));K=list(A);T=lambda s:re.sub('<[^>]+>','',s)
R={40:[('ให้ยาแก้ปวดก่อนป้อนน้ำครึ่งชั่วโมงจะกินได้ดีขึ้น','ให้ยาแก้ปวดก่อนป้อนน้ำ จะกินได้ดีขึ้น')],
77:[('ปัสสาวะทุกสองสามชั่วโมง ไม่กลั้นที่โรงเรียน','ปัสสาวะเป็นเวลา ไม่กลั้นที่โรงเรียน')],
160:[('แล้วดูผลสองสามวัน','แล้วดูว่าอาเจียนลดลงหรือไม่')],189:[('ไข้ไม่ลงในสองสามวันให้หา','ไข้ไม่ลงทั้งที่ได้ยาแล้วให้หา')]}
seen=set()
for f in sorted(glob.glob('/tmp/sp/*.txt')):
    D=eval('{'+open(f).read()+'}')
    for k,v in D.items():
        i=int(k)
        if 'v' in v:
            if i in V:v['v']={str(a):b for a,b in V[i].items()};seen.add(i)
            else:v.pop('v')if False else print('ไม่มีใน V',i,v['v'])
        s=json.dumps(v,ensure_ascii=False)
        for a,b in R.get(i,[]):
            if a not in s:print('MISS',i,a[:30])
            s=s.replace(a,b)
        D[k]=json.loads(s)
        if i in V:
            need=340-sum(len(T(x)) for x in A[K[i]]['variants']);got=sum(len(b)+1 for b in V[i].values())
            if got<need:print('สั้น',i,need-got)
    open(f,'w').write('\n'.join(repr(k)+':'+json.dumps(v,ensure_ascii=False)+',' for k,v in D.items())+'\n')
print(len(seen),set(V)-seen)
