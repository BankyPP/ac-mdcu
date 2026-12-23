import pymupdf,os
from PIL import Image,ImageChops,ImageDraw
G='/tmp/g/';IM='/home/claude/ac-mdcu/si/img/';NAMES={'Fon','Mook','Phum','Petch','Beam','TK','Mos'}
def trim(im):
    bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>12 else 0).getbbox()
    return im.crop((max(0,bb[0]-8),max(0,bb[1]-8),min(im.width,bb[2]+8),min(im.height,bb[3]+8))) if bb else None
def ren(f,p,name,start=None,end=None):
    P=pymupdf.open(G+f+'.pdf')[p-1];z=120/72*min(1,612/P.rect.width)*(1.35 if f=='K404' else 1);px=P.get_pixmap(matrix=pymupdf.Matrix(z,z));im=Image.frombytes('RGB',(px.width,px.height),px.samples);a,b=0,P.rect.height
    for bl in P.get_text('dict')['blocks']:
        for l in bl.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            if t in NAMES: ImageDraw.Draw(im).rectangle([v*z for v in l['bbox']],fill='white')
            if start and t.startswith(start): a=l['bbox'][1]-6
            if end and t.startswith(end): b=l['bbox'][1]-4
    im=trim(im.crop((0,int(a*z),im.width,int(b*z))))
    if im is None or im.height<30: return
    im.save(IM+name+'.jpg',quality=74);print(name,im.size)
Q={'401':[6,7],'402':[20,21,22,23,24],'403':[29,30],'404':[39,40,41],'408':[54,55]}
K={'402':[('K402',6,'SEQ'),('K402',7,None),('K402',8,None)],'403':[('K403',p,None) for p in range(7,14)]+[('K134',p,None) for p in range(6,13)],'404':[('K404',p,None) for p in list(range(53,60))+list(range(60,61))+list(range(62,69))]+[('S404',p,None) for p in range(21,26)],'408':[('K134',44,None),('K134',45,None)]}
for ro,ps in Q.items():
    for i,p in enumerate(ps): ren('Q134',p,f'gmr134_{ro}_{p}',{'401':'ข้อสอบ SEQs','402':'ข้อสอบ SEQs','403':'ข้อสอบ SEQs','404':'ข้อสอบ SEQs','408':'ข้อสอบ SEQs'}[ro] if i==0 else None)
for ro,L in K.items():
    for f,p,st in L: ren(f,p,f'gms134_{ro}_{f[0]}{f[1:]}_{p}' if f!='K134' else f'gms134_{ro}_K134_{p}',st)
