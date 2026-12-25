import json,glob,os,re,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/ac-mdcu/';F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
W,HM=1100,1500
def strips(lab,names,d):
    for n in names:
        p=glob.glob(R+f'{d}/{n}.*')
        if not p: print('MISSING',n);continue
        im=Image.open(p[0]).convert('RGB')
        if im.width>W: im=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS)
        y=0;k=0
        while y<im.height:
            h=min(HM-24,im.height-y)
            if im.height-y-h<120 and im.height-y>h: h=HM-24
            k+=1;yield (f'{lab} [{n}{"" if im.height<=HM-24 else " part%d"%k}]',im.crop((0,y,im.width,y+h)))
            y+=h if y+h>=im.height else h-60
def pack(st,pre):
    pages=[];cur=[];H=0
    for s in st:
        h=s[1].height+24
        if cur and H+h>HM: pages.append(cur);cur=[];H=0
        cur.append(s);H+=h
    if cur: pages.append(cur)
    out=[]
    for i,pg in enumerate(pages,1):
        w=max(700,max(im.width for _,im in pg));c=Image.new('RGB',(w,sum(im.height+24 for _,im in pg)),'white');D=ImageDraw.Draw(c);y=0
        for t,im in pg: D.rectangle((0,y,w,y+22),fill='#112');D.text((4,y+1),t,fill='white',font=F);c.paste(im,(0,y+24));y+=im.height+24
        fn=f'{pre}_{i:02d}.jpg';c.save(fn,quality=87);out.append(fn)
    return out
def mk(name,items,d):
    """items=[(key,imgs,textdict)]"""
    os.makedirs('/home/claude/w/b',exist_ok=True);st=[]
    for k,im,_ in items: st+=list(strips(k,im,d))
    pg=pack(st,f'/home/claude/w/b/{name}')
    json.dump({k:t for k,_,t in items},open(f'/home/claude/w/b/{name}.json','w'),ensure_ascii=False,indent=1)
    return len(pg)
if __name__=='__main__':
    tot=0;idx={}
    d=json.load(open('/tmp/all_data_ped.json'));g={}
    for k,q in d.items():
        if q.get('kimg'): g.setdefault('ped'+q['set'][4:]+q['ro'][2:],[]).append((k,q['kimg'],{x:q.get(x) for x in('page','page2','gray','key','notes')}))
    o=json.load(open('/tmp/all_data_obgyn.json'))
    for k,q in o.items():
        if q.get('kimg'): g.setdefault('ob'+(q['set'][4:]+q['ro'][2:] if q['ro'] else 'YZ'),[]).append((k,q['kimg'],{x:q.get(x) for x in('page','page2','gray','key','notes')}))
    for s,it in g.items():
        N=20;
        for i in range(0,len(it),N):
            nm=f'{s}_{i//N+1:02d}';n=mk(nm,it[i:i+N],'img');idx[nm]=(len(it[i:i+N]),n);tot+=n
    json.dump(idx,open('/home/claude/w/idx.json','w'));print(tot,len(idx));
    import collections;c=collections.Counter();c2=collections.Counter()
    for k,(a,b) in idx.items(): c[k.split('_')[0]]+=b;c2[k.split('_')[0]]+=a
    print({k:(c2[k],c[k]) for k in c})
