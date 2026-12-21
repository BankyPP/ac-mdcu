import warnings;warnings.filterwarnings('ignore')
import pymupdf as fitz,re,json,collections
d=fitz.open('src.pdf')
PUA={0xf701:'ิ',0xf702:'ี',0xf703:'ึ',0xf704:'ื',0xf705:'่',0xf706:'้',0xf707:'๊',0xf708:'๋',0xf709:'์',0xf70a:'่',0xf70b:'้',0xf70c:'๊',0xf70d:'๋',0xf70e:'์',0xf710:'ั',0xf711:'ํ',0xf712:'็',0xfb01:'fi',0xfb02:'fl'}
def fx(s):
    s=s.translate(PUA); s=re.sub(r'ํ([่้๊๋]?)า',r'\1ำ',s); s=re.sub(r'([่้๊๋])ํา',r'\1ำ',s); return s
LN=[] # page,y0,y1,text,colorset
cols=collections.Counter()
for pi,p in enumerate(d,1):
    L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']); 
            if not t.strip(): continue
            for s in l['spans']: cols[(hex(s['color']),s['font'],round(s['size'],1))]+=len(s['text'])
            L.append([l['bbox'][1],l['bbox'][3],l['bbox'][0],[(fx(s['text']),s['color'],s['font']) for s in l['spans']]])
    L.sort(key=lambda r:(round(r[0]),r[2]))
    # merge same baseline
    M=[]
    for r in L:
        if M and abs(r[0]-M[-1][0])<6: M[-1][3]+=r[3]; M[-1][1]=max(M[-1][1],r[1])
        else: M.append(r)
    for r in M: LN.append((pi,r[0],r[1],r[2],r[3]))
if __name__=='__main__':
    for k,v in cols.most_common(20): print(k,v)
    for l in LN:
        if l[0] in (4,5,51): print(l[0],round(l[1]),round(l[3]),[ (a,hex(c)) for a,c,f in l[4]])
