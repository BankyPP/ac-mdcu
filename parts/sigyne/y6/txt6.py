# ถอดตัวพิมพ์ + ไฮไลต์ ของแต่ละข้อ SI134 จาก PDF ตามแถว (ลายมือ/รูปที่แปะ ผู้ช่วยเติมเองด้วย R)
import pymupdf,re
PUA={0xf701:'ิ',0xf702:'ี',0xf703:'ึ',0xf704:'ื',0xf705:'่',0xf706:'้',0xf707:'๊',0xf708:'๋',0xf709:'์',0xf70a:'่',0xf70b:'้',0xf70c:'๊',0xf70d:'๋',0xf70e:'์',0xf710:'ั',0xf711:'ํ',0xf712:'็',0xfb01:'fi',0xfb02:'fl'}
D={};NAMES={'Fon','Mook','Phum','Petch','Beam','TK','Mos'}
def fx(s):
    s=s.translate(PUA);s=re.sub(r'ํ([่้๊๋]?)า',r'\1ำ',s);return re.sub(r'([่้๊๋])ํา',r'\1ำ',s)
def text(f,segs,col=None):
    d=D.setdefault(f,pymupdf.open(f));O=[]
    for p,a,b in segs:
        if 'K403' in f: a+=6;b-=11
        P=d[p-1];F=[x['rect'] for x in P.get_drawings() if x.get('fill') and x['fill'] not in((1,1,1),(0,0,0)) and 6<x['rect'].height<60 and x['rect'].width<P.rect.width*.9]
        for bl in P.get_text('dict')['blocks']:
            for l in bl.get('lines',[]):
                t=fx(''.join(s['text'] for s in l['spans'] if 'SFUI' not in s['font'])).strip()
                y=(l['bbox'][1]+l['bbox'][3])/2
                if not t or not a+2<=y<=b+4 or t in NAMES: continue
                r=pymupdf.Rect(l['bbox']);h=any(g.y0<=y<=g.y1 and min(r.x1,g.x1)-max(r.x0,g.x0)>.3*min(r.width,g.width) for g in F)
                c={s['color'] for s in l['spans'] if s['text'].strip()};red=bool(c&{0xff0000,0xff3131,0xbf63,0xb91c30,0xd5a6bd,0xc27ba0,0xd2f0c5})
                O.append((p,(1 if col and l['bbox'][0]>col else 0),round(l['bbox'][1]/4),l['bbox'][0],t,h,red))
    O.sort(key=lambda r:r[:4]);S=''
    for i,(_,_,_,_,t,h,red) in enumerate(O):
        t=(f'<b>[ไฮไลต์] {t}</b>' if h else f'[ตัวสี] {t}' if red else t)
        S+=(' ' if S else '')+t
    return re.sub(r'\s+',' ',S)
