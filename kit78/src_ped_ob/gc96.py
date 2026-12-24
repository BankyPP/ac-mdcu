import cv2,numpy as np
im=cv2.imread('img/qp78d_44.jpg');H,W=im.shape[:2];s=W/990;print(W,H,s)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
X=lambda a:94+(a-2)*(896-94)/17
Y=lambda h:188+(190-h)*(449.5-188)/30
dots=[(141,1102),(188,1042),(236,989),(283,944),(329,903),(377,857),(425,819),(470,782),(519,739),(553,686),(575,643),(586,610),(603,574),(618,530),(644,471),(692,435),
(141,1280),(189,1276),(239,1260),(285,1250),(332,1240),(378,1224),(424,1212),(472,1202),(519,1180),(566,1170),(589,1133),(612,1098),(635,1067),(660,1038),(690,1018),(710,1000)]
src=im.copy();bad=np.zeros((H,W),np.uint8)
for x,y in dots:cv2.circle(bad,(x,y),10,255,-1)
R=9
for x,y in dots:
    best=None
    yy,xx=np.mgrid[-15:16,-15:16];d2=np.hypot(xx,yy);ring=(d2>10)&(d2<=15);T=src[y-15:y+16,x-15:x+16].astype(float)
    for i in np.arange(-34,35):
        for j in np.arange(-50,51):
            sx,sy=round(i*47.18/2),round(j*43.58/5)
            if (i,j)==(0,0):continue
            u,v=x+sx,y+sy
            if not(96+15<u<894-15 and 190+15<v<1318-15) or bad[v-15:v+16,u-15:u+16].any():continue
            C=src[v-15:v+16,u-15:u+16].astype(float);e=np.abs(C-T)[ring].mean()
            if best is None or e<best[0]:best=(e,C)
    k=d2<=10.5;P0=im[y-15:y+16,x-15:x+16];P0[k]=best[1][k].astype(np.uint8)
bg=im[int(395*s),int(955*s)].tolist()
cv2.rectangle(im,(int(899*s),int(396*s)),(int(975*s),int(436*s)),bg,-1)
cv2.imwrite('/tmp/blank.png',im)
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
f=TTFont('/tmp/fs/fontsource-sarabun/files/sarabun-latin-700-normal.woff');f.flavor=None;f.save('/tmp/sb.ttf')
p=Image.open('/tmp/blank.png');d=ImageDraw.Draw(p);F=ImageFont.truetype('/tmp/sb.ttf',int(19*s))
d.text((914*s,394*s),'165',fill=(40,40,40),font=ImageFont.truetype('/tmp/sb.ttf',int(18*s)))
for a,b,w in[((602,945),(616,933),2),((630,921),(645,907),2),((548,529),(556,518),2),((682,281),(698,270),1),((639,323),(651,308),1),((575,455),(583,445),1),((621,389),(629,378),1)]:d.line([(a[0],a[1]+155),(b[0],b[1]+155)],fill=(40,40,40),width=w)
P=[(4,92),(5,100),(7.7,110),(10.2,122),(11.2,127),(12.3,132),(12.6,137),(13.2,142),(13.8,146),(14.3,149),(14.8,151),(15.3,153)]
for a,h in P:
    x,y,r=X(a)*s,Y(h)*s,4.6*s;d.ellipse((x-r,y-r,x+r,y+r),fill=(198,40,40),outline=(255,255,255))
y=Y(157)*s;x=898*s
d.polygon([(x,y),(x+13*s,y-6*s),(x+13*s,y+6*s)],fill=(198,40,40));d.text((x+15*s,y-13*s),'MPH',fill=(198,40,40),font=F)
p=p.convert('RGB').crop((0,int(155*s),W,int(1352*s)));p.save('img/qp77x_96.jpg',quality=86)
Image.open('img/pdr01_edward_limb.jpg').crop((0,0,575,264)).save('img/qp77x_56.jpg',quality=92)
