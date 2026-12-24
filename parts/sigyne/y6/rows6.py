# หาแถวของแต่ละข้อใน SI134 → rows6.json {src:{num:[[page,y0,y1],…]}}
import pymupdf,re,json
G='/tmp/g/'
def lines(d,pages,xmax):
    L=[]
    for p in pages:
        for b in d[p-1].get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip()
                if t and l['bbox'][0]<xmax: L.append((p,l['bbox'][1],t))
    return sorted(L,key=lambda r:(r[0],r[1]))
def find(f,pages,nums,xmax,end=None,lab=None,sh=None):
    lo,hi=sh or ((-5,-5) if f=='Q134' and pages[0]<21 else (-7,9) if f=='K403' else (1,1))
    d=pymupdf.open(G+f+'.pdf');pages=list(pages);L=lines(d,pages,xmax);st=[];i=0
    for n in nums:
        j=next((k for k in range(i,len(L)) if re.match(r'^%d\s*\.?(\s|$|\D)'%n,L[k][2]) and re.match(r'^%d\s*\.'%n,L[k][2]) or (k>=i and L[k][2]==str(n))),None) if True else None
        j=None
        for k in range(i,len(L)):
            if 'านวน' not in L[k][2] and (re.match(r'^%d\s*\.'%n,L[k][2]) or L[k][2]==str(n)): j=k;break
        if j is None: st.append(None);print('none',f,n);continue
        st.append(L[j]);i=j+1
    e=end and next((l for l in L if re.search(end,l[2]) and (l[0],l[1])>(st[-1][0],st[-1][1])),None)
    out={}
    for k,s in enumerate(st):
        if not s: continue
        nx=next((x for x in st[k+1:] if x),None) or e or (pages[-1],9e9,'');seg=[]
        for p in range(s[0],nx[0]+1):
            H=d[p-1].rect.height;a=s[1]+lo if p==s[0] else 0;b=nx[1]+hi if p==nx[0] else H
            if b-a>12: seg.append([p,round(a),round(min(b,H))])
        out[(lab or nums)[k]]=seg
    return out
if __name__=='__main__':
    d=pymupdf.open(G+'Q134.pdf')
    for i,p in enumerate(d,1):
        t=p.get_text();print(i,[x for x in re.findall(r'Rotation 40\d|ข้อสอบ MCQs|ข้อสอบ SEQs|ข้อสอบ MEQs',t)],end=' ')
    print()
    N1=list(range(1,23))+[25,32,36,37,38,39,43,45,50]
    R={}
    R['q401a']=find('Q134',range(1,7),N1,95,'ข้อสอบ SEQs')
    R['q401b']=find('Q134',range(9,14),N1,95)
    json.dump(R,open('rows6.json','w'))
    print({k:v for k,v in R['q401b'].items()})
