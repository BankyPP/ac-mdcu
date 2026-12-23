# หาแถวของแต่ละข้อใน M01 และ key แบบเอกสาร → rows.json {src: {num: [[page,y0,y1],...]}}
import pymupdf as fitz,glob,re,json
U='/mnt/user-data/uploads/'
f=lambda p:fitz.open(glob.glob(U+p+'-*')[0])
def lines(d,pages,xmax):
    L=[]
    for p in pages:
        for b in d[p-1].get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip()
                if t and l['bbox'][0]<xmax: L.append((p,l['bbox'][1],t))
    return sorted(L,key=lambda r:(r[0],r[1]))
def find(d,pages,nums,xmax,end=None):
    L=lines(d,pages,xmax); st=[];i=0
    for n in nums:
        j=next((k for k in range(i,len(L)) if re.match(r'^'+re.escape(str(n))+r'(x)?\s*([.)]|$|\s)',L[k][2]) ),None)
        if j is None: st.append(None); continue
        st.append(L[j]); i=j+1
    e=end and next((l for l in L if l[2].startswith(end) and (st[-1] is None or (l[0],l[1])>(st[-1][0],st[-1][1]))),None)
    out={}
    for k,s in enumerate(st):
        if not s: out[k+1]=None; continue
        nx=next((x for x in st[k+1:] if x),None) or e or (pages[-1],9e9,'')
        seg=[]
        for p in range(s[0],nx[0]+1):
            H=d[p-1].rect.height; a=s[1]-6 if p==s[0] else 0; b=nx[1]-6 if p==nx[0] else H
            if b-a>12: seg.append([p,round(a),round(min(b,H))])
        out[k+1]=seg
    return out
def anc(d,pages,A,end):
    L=lines(d,pages,140);st=[];i=0
    for n,a in enumerate(A,1):
        j=next((k for k in range(i,len(L)) if re.match(r'^%d\s*\.\s*'%n+a,L[k][2])),None)
        if j is None: print('ANC none',n,a); st.append(None);continue
        st.append(L[j]);i=j+1
    e=next((l for l in L if l[2].startswith(end)),(pages[-1],9e9,''));out={}
    for k,s in enumerate(st):
        if not s: out[k+1]=None;continue
        nx=next((x for x in st[k+1:] if x),None) or e;seg=[]
        for p in range(s[0],nx[0]+1):
            H=d[p-1].rect.height;a=s[1]-6 if p==s[0] else 0;b=nx[1]-6 if p==nx[0] else H
            if b-a>12: seg.append([p,round(a),round(min(b,H))])
        out[k+1]=seg
    return out
R={}
m=f('024aef94')
R['q401']=find(m,range(2,7),range(1,31),100,'Short essay')
R['q402']=find(m,range(9,16),range(1,35),105,'MEQ')
R['q403']=find(m,range(17,20),range(1,15),100,'SEQ')
R['q404']=find(m,range(21,27),[1,2,3,9,10,11,1,6,7,8,9,31,32,33,34,35,46,47,48,49,50],100,'SEQ')
R['q405']=find(m,[29],[1],100,'OSCE')
R['q406']=find(m,range(31,37),range(1,33),100,'MEQ')
R['q407']=find(m,range(39,47),range(1,46),100,'SEQ')
R['q408']=find(m,range(47,52),range(1,34),105,'MEQ')
k=f('697465b0'); R['k401']=anc(k,range(1,15),['A 19','Group','A patient has a 10','Malodor','A 25','Female pel','Hormone that','A 16','Cervical tend','Post-co','66 year','ข','ผญ','A female patient has ab','A 30','A female patient has low','\\(ภาพ','ใส','What is the mech','Woman sec','ยาอะไร','jerky','50','Advantage','ผ','ผ','แต','ไอ','ค','Subtotal'],'Short essay')
k=f('f208b021'); R['k404']=anc(k,range(1,8),['$','NILM','ผ','pH','ข','48','Asym','Main','ข','ข','Gray','A 65','Most','Under','Pruritus','Vulva','เด','LMP','25','aris','ญ'],'SEQ')
k=f('6a0da9c2'); R['k406']=find(k,range(2,8),range(1,33),110,'MEQ')
k=f('a3a5515e'); R['k408']=find(k,range(1,15),range(1,34),110,'MEQ')
json.dump(R,open('rows.json','w'))
for a,b in R.items(): print(a,'none',[n for n,v in b.items() if not v],{n:v for n,v in b.items() if v and (len(v)>2)} and [n for n,v in b.items() if v and len(v)>2], [ (n,v) for n,v in list(b.items())[:2]])
for i,p in enumerate(m,1):
    for im in p.get_images():
        for r in p.get_image_rects(im[0]): print('IMG',i,[round(x) for x in r])
