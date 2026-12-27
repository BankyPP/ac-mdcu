# รูป fs3_* จากไฟล์ "สรุป Surgical instrument" (6 หน้า) ผู้ใช้ส่ง 27 ธ.ค. 2026 22:21 · pdfimages -png <pdf> /tmp/s4/im/a แล้วรันไฟล์นี้
import cv2,numpy as np
I=lambda n:cv2.imread(f'/tmp/s4/im/a-{n:03d}.png')
def paint(im,boxes):          # ลบชิ้นอื่นที่ติดมา: ถมด้วยสีพื้นหลังแถวนั้น ขอบเบลอ
    h,w=im.shape[:2];im=im.astype(np.float32)
    for l,r,t,b,*ref in boxes:
        a,c,d,e=int(l*w),int(r*w),int(t*h),int(b*h);R=im[d:e,a:c].reshape(-1,3);med=np.median(R,0);bg=R[np.abs(R-med).sum(1)<60].mean(0)
        if ref:x,y=int(ref[0]*w),int(ref[1]*h);bg=im[y-15:y+15,x-15:x+15].reshape(-1,3).mean(0)
        m=np.zeros((h,w),np.float32);m[max(d,0):e,max(a,0):c]=1;k=max(3,int(.006*w))|1;m=cv2.GaussianBlur(m,(k,k),0)[...,None]
        im=im*(1-m)+(bg+np.random.default_rng(1).normal(0,2.5,(h,w,1)))*m
    return im.clip(0,255).astype(np.uint8)
def crop(n,l=0,r=1,t=0,b=1,rm=()):
    im=paint(I(n),rm);h,w=im.shape[:2];return im[int(t*h):int(b*h),int(l*w):int(r*w)]
def side(*L):
    h=max(x.shape[0] for x in L);L=[cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h)) for x in L];g=np.full((h,8,3),255,np.uint8);o=[]
    for x in L:o+=[x,g]
    return np.hstack(o[:-1])
def nolabel(im):               # ลบตัวหนังสือสีดำ
    m=cv2.dilate((im.max(2)<62).astype(np.uint8)*255,np.ones((9,9),np.uint8));return cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
sb=paint(nolabel(I(113)),[(.33,.435,0,.45),(.33,.388,.4,.585)]);sm=paint(nolabel(I(113)),[(.64,.682,0,.32,.80,.62)]);H,W=sb.shape[:2]
soft=lambda im:cv2.GaussianBlur(cv2.resize(cv2.resize(im,None,fx=.16,fy=.16,interpolation=cv2.INTER_AREA),None,fx=2.6,fy=2.6,interpolation=cv2.INTER_CUBIC),(0,0),1.1)   # ภาพใบมีดในไฟล์เป็นพิกเซลหยาบ
O=dict(crile=crop(2,0,.255,.07,.66),tonsil=crop(2,.13,.45,.23,.98,[(.362,.45,.60,.80),(.12,.25,.2,.675)]),kelly=crop(2,.365,.615,0,.79),kocher=crop(2,.52,.80,.22,.98,[(.52,.612,.60,.80),(.725,.80,.60,.80)]),rochester=crop(2,.73,.99,.08,.79),rightangle=crop(7,0,1,.02,1),
towel=crop(4,.05,.31,.25,.79),sponge=crop(4,.235,.54,0,.96,[(.2,.305,.60,.78),(.5,.56,.66,.80)]),babcock=crop(4,.5,.712,.18,.84),allis=crop(4,.712,.985,.19,.80),
adson=crop(20,.04,.21,.36,.84),tooth=side(crop(20,.30,.41,.33,.93),crop(18,.29,.46,.29,.90)),nontooth=side(crop(20,.425,.49,.35,.91),crop(18,.455,.52,.33,.86)),
longnon=side(crop(20,.675,.74,.02,.93),crop(18,.66,.745,.03,.94)),finetooth=side(crop(20,.765,.83,.04,.94),crop(18,.76,.84,.04,.94)),finenon=side(crop(20,.86,.935,.05,.95),crop(18,.855,.93,.05,.96)),
debakey=I(34),debakeytip=I(44),debakeyclamp=crop(38,0,1,.10,1),doyenclamp=I(40),payr=I(42),needleh=I(28),castro=I(36),
richardson=crop(48,.19,.555,.06,.42),balfour=crop(48,.57,1,0,1,[(.57,.835,.5,.86)]),deaver=crop(48,0,.39,.36,.98,[(.185,.42,.28,.425)]),malleable=crop(48,.395,.83,.5,.88),
langenbeck=I(54),doyenret=I(56),weitlaner=I(58),weitlaner2=I(64),gelpi=I(66),gelpi2=I(60),stmark=I(62),
handle3=crop(70,.05,.125,.04,.98),handle4=crop(70,.25,.32,.01,.98),blade12=soft(crop(70,.525,.565,.60,.85)),blade22=soft(crop(70,.828,.872,.22,.53)),blade23=soft(crop(70,.82,.875,.52,.92)),
metz=crop(74,.05,.965,0,.48,[(.64,.795,.365,.5)]),mayocv=crop(74,.11,.80,.37,.65),mayost=crop(74,.10,.84,.65,.95),poole=I(80),frazier=I(78),yankauer=I(76),
jp=I(90),jptube=I(96),penrose=I(84),penrose2=I(86),minivac=crop(94,0,1,0,.80),ttube=crop(109,0,.50),levin=I(118),salem=I(120),moss=I(115),
blakemore=sb[int(.02*H):int(.98*H),int(.335*W):int(.655*W)],minnesota=sm[int(.05*H):int(.90*H),int(.645*W):int(.98*W)],icd=I(122),fluted=I(126),malecot=I(128),redrubber=I(130),djj=I(136),ostbase=crop(144,0,.45),ostbag=crop(144,.47,1,.21,1),fogarty=I(146),mesh=I(152),stentgraft=I(154))
for k,im in O.items():
    h,w=im.shape[:2];s=min(1,800/max(h,w))
    if s<1:im=cv2.resize(im,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    elif max(h,w)<420:im=cv2.resize(im,None,fx=420/max(h,w),fy=420/max(h,w),interpolation=cv2.INTER_CUBIC)
    O[k]=im;cv2.imwrite(f'img/fs3_{k}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,86])
c=11;S=190;K=list(O);o=np.full(((len(K)-1)//c*S+S,c*S,3),120,np.uint8)
for i,k in enumerate(K):
    im=O[k];z=min((S-6)/im.shape[1],(S-22)/im.shape[0]);im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);y,x=i//c*S,i%c*S;o[y+18:y+18+im.shape[0],x:x+im.shape[1]]=im;cv2.putText(o,k,(x,y+13),0,.45,(0,255,255),1)
cv2.imwrite('/tmp/s4/sheet.jpg',o);print(len(K))
