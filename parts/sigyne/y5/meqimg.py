import pymupdf as fitz,glob,re,sys
from PIL import Image,ImageChops
U='/mnt/user-data/uploads/';IM='/home/claude/ac-mdcu/si/img/'
D=lambda s:fitz.open(glob.glob(U+s+'-*')[0])
def trim(im):
    bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>12 else 0).getbbox()
    return im.crop((max(0,bb[0]-8),max(0,bb[1]-8),min(im.width,bb[2]+8),min(im.height,bb[3]+8))) if bb else None
m=D('024aef94');out=[]
E={'401':(6,7),'402':(14,15),'403':(19,19),'404':(26,27),'406':(36,37),'407':(44,45),'408':(51,52)}
def ren(d,p,name,y0=0):
    px=d[p-1].get_pixmap(dpi=120);im=Image.frombytes('RGB',(px.width,px.height),px.samples);im=trim(im.crop((0,int(y0*120/72),im.width,im.height)))
    if im is None or im.height<30: return
    im.save(IM+name+'.jpg',quality=74);out.append((name,im.size))
for ro,(a,b) in E.items():
    st=False
    for p in range(a,b+1):
        y=0
        if not st:
            for bl in m[p-1].get_text('dict')['blocks']:
                for l in bl.get('lines',[]):
                    t=''.join(s['text'] for s in l['spans']).strip()
                    if re.match(r'^(MEQ|SEQ|Short essay)$',t) and not st: y=l['bbox'][1]-6;st=True
        if st: ren(m,p,f'gmr133_{ro}_{p}',y)
    print(ro,st)
for ro,s,ps in (('401','697465b0',range(14,19)),('402','98e0cc15',range(36,47)),('403','6832553b',range(18,27)),('404','f208b021',range(7,12)),('406','6a0da9c2',range(7,9)),('407','d5957852',range(50,57)),('408','a3a5515e',range(15,22))):
    d=D(s)
    for p in ps: ren(d,p,f'gms133_{ro}_{p}')
print(*out,sep='\n')
