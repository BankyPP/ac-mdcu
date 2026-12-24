# รูปของ Gyne SI Formative: gfq_* = รูปโจทย์ · gk134_form<ไฟล์>_* = หน้าไฟล์ (โจทย์+เฉลย) · คนที่ติดในรูปถ่ายปิดด้วยกรอบเทา
import pymupdf as fitz,cv2,numpy as np,re
from PIL import Image,ImageOps
W='/home/claude/w/';OUT='/home/claude/ac-mdcu/si/img/'
def sv(im,n,mw=760,q=84):
    if im.width>mw: im=im.resize((mw,round(im.height*mw/im.width)),Image.LANCZOS)
    im.convert('RGB').save(OUT+n+'.jpg',quality=q)
def stack(L,w=900):
    L=[i.convert('RGB') for i in L];L=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in L]
    c=Image.new('RGB',(w,sum(i.height for i in L)),'white');y=0
    for i in L:c.paste(i,(0,y));y+=i.height
    return c
def warp(p,quad,s,ht=None):
    a=np.array(Image.open(p).convert('RGB'));q=np.float32(quad)*s
    w=int(max(np.linalg.norm(q[1]-q[0]),np.linalg.norm(q[2]-q[3])));h=int(max(np.linalg.norm(q[3]-q[0]),np.linalg.norm(q[2]-q[1])))
    M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[w,0],[w,h],[0,h]]));return Image.fromarray(cv2.warpPerspective(a,M,(w,h)))
# ---- combined file
d=fitz.open(W+'all.pdf');H={}
for p in range(1,26):
    for b in d[p].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            m=re.match(r'\s*ข\S*อ\s*(\d+\.\d+)',''.join(s['text'] for s in l['spans']))
            if m:H.setdefault(m[1],[]).append((p,l['bbox'][0]>400,l['bbox'][1]))
allh=sorted(h for v in H.values() for h in v)
def reg(h,dpi=170):
    p,r,y=h;nx=[t[2] for t in allh if t[0]==p and t[1]==r and t[2]>y];y1=(nx[0]-7) if nx else 535
    # หัวบทถัดไปอยู่ระหว่างข้อ → ตัดที่ช่องว่างท้ายเนื้อหา
    pg=d[p];x0,x1=(436,822) if r else (44,430)
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans'])
            if re.match(r'\s*บทที่ ?\d+$',t) and y<l['bbox'][1]<y1 and (l['bbox'][0]>400)==r:y1=l['bbox'][1]-6
    px=pg.get_pixmap(dpi=dpi,clip=fitz.Rect(x0,y-6,x1,y1));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
    bb=ImageOps.invert(im.convert('L')).point(lambda v:255 if v>14 else 0).getbbox();return im.crop((0,0,im.width,min(im.height,bb[3]+8)))
for k,v in H.items():
    assert len(v)==2,(k,v);sv(stack([reg(v[0]),reg(v[1])]),'gk134_formall_'+k.replace('.','-'),900,82)
for p in range(1,17):
    for i in d[p].get_image_info(xrefs=True):
        x,y,x2,_=i['bbox'];r=x>400;c=[(h[2],k) for k,v in H.items() for h in v[:1] if h[0]==p and h[1]==r and h[2]<y+2];k=max(c)[1]
        px=fitz.Pixmap(d,i['xref']);px=fitz.Pixmap(fitz.csRGB,px) if px.n!=3 else px;n='gfq_'+k.replace('.','-')
        im=Image.frombytes('RGB',(px.width,px.height),px.samples)
        import os
        if k in('8.1','12.7'):n+='a' if k not in globals().setdefault('S',set()) else 'b';S.add(k)
        sv(im,n)
px=d[2].get_pixmap(dpi=200,clip=fitz.Rect(441,78,827,268));sv(Image.frombytes('RGB',(px.width,px.height),px.samples),'gfq_3-2',900)
# ---- 402 (ภาพถ่ายซีด: ปรับระดับ)
def lv(im):
    a=np.array(im).astype(np.uint8);lo,hi=np.percentile(a,1),np.percentile(a,99.3);t=np.clip((np.arange(256)-lo)/(hi-lo),0,1)**1.15*255;return Image.fromarray(cv2.LUT(a,t.astype(np.uint8)))
R=lambda a,b,c,e:[(a,b),(c,b),(c,e),(a,e)]
for i,q in {1:R(78,68,467,318),2:R(121,54,455,289),4:R(133,43,503,339),5:R(195,70,450,340),6:R(137,35,502,306),7:R(18,85,583,271),8:R(160,28,490,282)}.items():
    p=f'{W}x/402-{i-1:03d}.jpg';sv(lv(warp(p,q,Image.open(p).width/600)),f'gfq_402-{i}')
f=fitz.open(W+'402.pdf')
for i in range(10):
    px=f[i].get_pixmap(dpi=110,clip=fitz.Rect(0,163,612,628));sv(Image.frombytes('RGB',(px.width,px.height),px.samples),f'gk134_form402_{i+1}',900,82)
# ---- 403
sv(warp(W+'x/403-003.jpg',[(170,51),(412,85),(416,205),(164,197)],1705/600),'gfq_403-4')
g=fitz.open(W+'403.pdf');px=g[10].get_pixmap(dpi=150);K=Image.frombytes('RGB',(px.width,px.height),px.samples);print('key403',K.size)
for i in range(10):
    im=Image.open(f'{W}x/403-{i:03d}.jpg').convert('RGB');sv(im.crop((0,0,int(im.width*.875),int(im.height*.93))) if i else im,f'gk134_form403_{i+1}',800,82)
sv(K,'gk134_form403_key',900,82)
# ---- 404
h=fitz.open(W+'404.pdf');z=[im for p in h for im in []]
rows=[(0,20,148),(0,168,296),(0,315,436),(0,452,576),(1,16,133),(1,145,260),(1,268,383),(1,397,516),(2,19,136),(2,150,264)]
for i,(p,a,b) in enumerate(rows):
    px=h[p].get_pixmap(dpi=230,clip=fitz.Rect(38,a,410,b));sv(Image.frombytes('RGB',(px.width,px.height),px.samples),f'gk134_form404_{i+1}',1000,84)
def r404(p,q,n):
    px=h[p].get_pixmap(dpi=500);Image.frombytes('RGB',(px.width,px.height),px.samples).save('/tmp/r.png');sv(warp('/tmp/r.png',q,2.5),n)
r404(0,[(268,542),(420,533),(430,692),(267,699)],'gfq_404-2');r404(1,[(201,88),(515,74),(530,264),(195,272)],'gfq_404-5')
# ---- 408
X=lambda i:f'{W}x/408-{i:03d}.png'
Q={1:(0,[(222,47),(382,70),(381,337),(219,332)]),2:(2,[(155,28),(453,62),(456,299),(157,296)]),3:(4,[(160,77),(405,102),(409,305),(161,302)]),4:(6,[(163,67),(428,95),(430,286),(162,284)]),6:(10,[(137,28),(412,72),(416,299),(137,294)]),7:(12,[(180,38),(439,72),(439,284),(176,271)]),8:(14,[(125,26),(466,62),(469,301),(125,294)]),9:(16,[(78,44),(482,85),(493,325),(75,320)]),10:(18,[(127,82),(482,119),(483,329),(126,320)])}
for i,(n,q) in Q.items():sv(warp(X(n),q,4),f'gfq_408-{i}')
C={1:[(50,236,175,340),(5,320,217,450)],2:[(40,255,169,335),(0,325,224,450)],3:[(15,282,118,365),(0,355,172,450),(462,195,600,450)],4:[(80,242,192,335),(45,325,206,450)],5:[(40,238,172,345),(0,335,212,450),(205,362,229,450)],6:[(38,262,138,345),(0,335,142,450)],7:[(25,262,144,345),(0,338,155,450),(150,390,220,450)],8:[(70,264,196,370),(0,362,226,450)],9:[(0,322,70,450),(60,405,85,450),(430,297,600,450)],10:[(0,282,121,450),(118,405,185,450),(500,205,600,450)]}
A={1:(1,235,[]),2:(3,285,[]),3:(5,295,[]),4:(7,280,[]),5:(9,303,[]),6:(11,312,[(60,278,156,312)]),7:(13,308,[]),8:(15,392,[(25,355,122,392)]),9:(17,293,[]),10:(19,293,[])}
def cov(n,rs,y1=450):
    a=np.array(Image.open(X(n)).convert('RGB').resize((1200,900),Image.LANCZOS))
    for r in rs:cv2.rectangle(a,(r[0]*2,r[1]*2),(r[2]*2,r[3]*2),(120,120,120),-1)
    return Image.fromarray(a[:y1*2])
for i in C:
    n,y,rs=A[i];sv(stack([cov(n-1,C[i]),cov(n,rs,y)]),f'gk134_form408_{i}',800,82)
