from PIL import Image,ImageDraw
A='/tmp/r3/';B='/tmp/pk/';O='/home/claude/ac-mdcu/img/'
C=dict(nylon=(A+'a1_0',),prolene=(A+'a1_1',),pds=(A+'a1_2',),vicryl=(A+'a1_3',),silk=(A+'a1_4',),catgut=(A+'a1_5',),retention=(A+'a1_7',),
plaingut=(B+'10_3',.345,.665,.05,.405),
tooth=(A+'a2_0',),nontooth=(A+'a2_1',),sponge=(A+'a2_2',),towel=(A+'a2_3',),allis=(A+'a2_4',),babcock=(A+'a2_5',),debakey=(A+'a2_6',),kocher=(A+'a2_7',),arterial=(A+'a2_8',),mosquito=(A+'a2_9',),tonsil=(A+'a2_10',),rightangle=(A+'a2_11',),
mayo_s=(A+'a2_12',0,1,0,.48),mayo_c=(A+'a2_12',0,1,.5,1),metz=(A+'a2_13',),balfour=(A+'a3_0',),thompson=(A+'a3_1',),deaver=(A+'a3_2',),senn=(A+'a3_3',),army=(A+'a3_4',),mall1=(A+'a3_5',),richardson=(A+'a3_6',),
lapcam=(A+'a3_8',0,.40,0,.64),laplens=(A+'a3_8',.30,1,0,.64),veress=(A+'a3_9',.02,.27,0,.61),trocar=(A+'a3_9',.335,.64,.04,.52),lapinst=(A+'a3_9',.69,1,.04,.53),
strip=(A+'a3_10',),staple=(A+'a3_11',),hemoclip=(A+'a3_12',),cautery=(A+'a3_13',),procto=(A+'a3_14',),graft=(A+'a3_15',),ng=(A+'a4_0',),picc=(A+'a4_2',),jp=(A+'a4_3',),redi1=(A+'a4_4',),redi2=(A+'a4_5',),penrose=(A+'a4_6',),
foley2=(A+'a4_8',.02,1,.41,.745),foley3=(A+'a4_8',.02,1,.60,.95),djj=(A+'a4_9',),bag1=(A+'a4_10',),bag2=(A+'a4_11',),
duoderm=(A+'a5_0',),tegaderm=(A+'a5_1',),bactigras=(A+'a5_2',),foam=(A+'a5_3',),fixomull=(A+'a5_4',),ioban=(A+'a5_5',),transpore=(A+'a5_6',),bandage=(A+'a5_7',),terramycin=(A+'a5_8',),innotape=(A+'a5_9',),powder=(A+'a5_11',),paste=(A+'a5_12',),film=(A+'a5_13',),powder2=(A+'a5_14',),paste2=(A+'a5_15',),
needleh=(B+'17_7',.075,.93,.165,.96),procto2=(B+'18_5',.03,.24,0,1),sigscope=(B+'19_0',),colono=(B+'53_0',0,1,.04,.79),kelly4=(B+'17_10',.2,.985,0,.50),mosq4=(B+'17_10',.2,.985,.5,1))
OUT={}
for k,v in C.items():
    im=Image.open(v[0]+'.png').convert('RGB');w,h=im.size
    if k=='foley2':ImageDraw.Draw(im).polygon([(x*w,y*h) for x,y in((.14,.38),(.2,.50),(.35,.60),(.5,.63),(.68,.60),(.80,.50),(.80,.38))],fill='white');ImageDraw.Draw(im).rectangle((0,.60*h,.13*w,h),fill='white');ImageDraw.Draw(im).rectangle((0,.66*h,.17*w,h),fill='white');ImageDraw.Draw(im).rectangle((.80*w,.60*h,w,h),fill='white')
    if k=='foley3':ImageDraw.Draw(im).polygon([(x*w,y*h) for x,y in((.12,.56),(.17,.68),(.3,.78),(.45,.845),(.6,.84),(.74,.77),(.815,.68),(.80,.60),(1,.60),(1,.56))],fill='white')
    if len(v)>1: im=im.crop((int(v[1]*w),int(v[3]*h),int(v[2]*w),int(v[4]*h)))
    w,h=im.size;D=ImageDraw.Draw(im);f=lambda a,b,c,d,col='white':D.rectangle((a*w,b*h,c*w,d*h),fill=col)
    if k=='ng': f(.44,.04,.625,.40);f(.73,.05,.81,.13);f(.345,.55,.48,.69);f(.40,.50,.425,.56)
    if k=='kelly4': f(0,.36,.17,.64)
    if k=='mosq4': f(0,.37,.12,.68)
    if k=='lapcam': pass
    if k=='ioban': pass
    im.thumbnail((800,800));OUT[k]=im
    im.save(O+f'fs2_{k}.jpg',quality=86)
K=list(OUT);c=9;s=212;o=Image.new('RGB',(c*s,(len(K)//c+1)*s),'gray');D=ImageDraw.Draw(o)
for i,k in enumerate(K):
    im=OUT[k].copy();im.thumbnail((s-5,s-19));o.paste(im,(i%c*s,i//c*s+16));D.text((i%c*s,i//c*s),k,fill='yellow',font_size=14)
o.save('/tmp/r3/fc.jpg');print(len(K))
