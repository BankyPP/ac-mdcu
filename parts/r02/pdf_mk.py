import re,base64,glob,sys
from playwright.sync_api import sync_playwright
def ff(fam,pk,ws):
    o=''
    for w,st in ws:
        for sub in ('thai','latin','latin-ext'):
            g=glob.glob(f'node_modules/@fontsource/{pk}/files/{pk}-{sub}-{w}-{st}.woff2')
            if g:
                ur={'thai':'U+0E01-0E5B,U+200C-200D,U+25CC','latin':'U+0000-00FF,U+2013-2014,U+2018-201E,U+2022,U+2026,U+20AC','latin-ext':'U+0100-02FF,U+1E00-1EFF'}[sub]
                o+=f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};unicode-range:{ur};src:url(data:font/woff2;base64,{base64.b64encode(open(g[0],'rb').read()).decode()})}}"
    return o
CSS=ff('Kanit','kanit',[(400,'normal'),(500,'normal'),(600,'normal'),(700,'normal')])+ff('Sarabun','sarabun',[(400,'normal'),(700,'normal'),(400,'italic')])+'''
@page{size:420mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Sarabun,"DejaVu Sans";color:#1c2430}
.pg{width:420mm;height:297mm;padding:7mm 8mm 6mm;page-break-after:always;position:relative;display:flex;flex-direction:column;gap:2.4mm;overflow:hidden}
.hd{display:flex;align-items:flex-end;gap:5mm;border-bottom:.8mm solid #1f3a5f;padding-bottom:1.6mm}
.hd h1{font:700 21pt Kanit;color:#1f3a5f;line-height:1.15}.hd .s{font:500 11.5pt Kanit;color:#55637a;flex:1}.hd .l{font:400 8.5pt Kanit;color:#55637a;text-align:right}
.rows{flex:1;display:flex;flex-direction:column;gap:2.4mm;justify-content:flex-start;min-height:0}
.g{border:.6mm solid var(--c);border-radius:3mm;padding:0 2mm 2mm;background:#fff}.g>h2{font:600 11.5pt Kanit;color:#fff;background:var(--c);margin:0 -2mm 2mm;padding:.7mm 3.5mm;border-radius:2mm 2mm 0 0}
.r{display:flex;gap:2mm}.r+.r{margin-top:2mm}.gr{display:flex;gap:2.4mm}.gr>.g{min-width:0}
.b{border:.25mm solid color-mix(in srgb,var(--c) 45%,#fff);border-radius:2mm;padding:1.5mm 2.4mm;background:color-mix(in srgb,var(--c) 4%,#fff);min-width:0;font-size:var(--f);line-height:1.38}
.b h3{font:600 calc(var(--f)*1.12) Kanit;color:var(--c);margin-bottom:.6mm;line-height:1.25}.b h3 i{font:400 7.5pt Kanit;float:right;border:.2mm solid var(--c);border-radius:3mm;padding:0 1.6mm;margin-top:.6mm}
ul,ol{padding-left:4.2mm}li{margin:.15mm 0}em{color:#c0182b;font-style:normal;font-weight:700}u{text-decoration:none;background:#e9f6ec;color:#19713a;font:500 .82em Kanit;border-radius:1mm;padding:0 1mm}
table{border-collapse:collapse;width:100%}th{font:600 calc(var(--f)*.98) Kanit;background:var(--c);color:#fff;text-align:left;padding:.5mm 1.5mm}td{border-bottom:.2mm solid color-mix(in srgb,var(--c) 30%,#fff);padding:.4mm 1.5mm;vertical-align:top}
.m{background:#fff6cf;border:.35mm dashed #c79a13}.m h3{color:#8a6500}.w{background:#fff0ee;border-color:#e2968d}.w h3{color:#a8281b}
.p{position:absolute;right:8mm;bottom:2mm;font:500 9pt Kanit;color:#55637a}'''
def b(w,t,ref,body,k=''): return f'<div class="b {k}" style="flex:{w} 1 0"><h3>{"<i>"+ref+"</i>" if ref else ""}{t}</h3>{body}</div>'
def u(*a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def o(*a): return '<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def t(h,*r): return '<table><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
def R(*b): return '<div class="r">'+''.join(b)+'</div>'
def G(c,ttl,*rows,w=None): return f'<div class="g" style="--c:{c}{";flex:"+str(w)+" 1 0" if w else ""}"><h2>{ttl}</h2>{"".join(rows)}</div>'
def GR(*g): return '<div class="gr">'+''.join(g)+'</div>'
C1,C2,C3,C4,C5,C6='#1d5fa8','#a8325e','#1f7a55','#8a4b14','#5b3c9c','#0e7480'
exec(open('pdf_content.py').read())
L=[x for _,r in PAGES for x in r]
SPLIT=[('สูติศาสตร์ · น้ำเดิน · ความดันสูง · เลือดออก · ครรภ์ระยะแรก',L[:4]),('สูติศาสตร์ · แพ้ท้อง โรคหัวใจ การคลอด  +  นรีเวช · มดลูก Endometriosis',L[4:8]),('นรีเวช · รังไข่ ปากมดลูก STI ถูกข่มขืน',L[8:12]),('ตอบสอบ · เห็นแบบนี้ตอบแบบนี้ · ตัวเลข · จุดที่ไฟล์ล้าสมัย',L[12:])]
PAGES=SPLIT;N=len(PAGES)
h='<html><head><meta charset=utf-8><style>'+CSS+'</style></head><body>'+''.join(f'<div class="pg" style="--f:10pt"><div class="hd"><h1>ไฟล์ดำ MEQ</h1><div class="s">{s}</div><div class="l">OB-GYN MDCU · R02 (A = PG/EXE · B = Key 2024)<br><em>แดง</em> = ต้องจำ · <u>เสริม</u> = เติมจาก guideline</div></div><div class="rows">{"".join(x)}</div><div class="p">{i+1}/{N}</div></div>' for i,(s,x) in enumerate(PAGES))+'</body></html>'
open('r02.html','w').write(h)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page();pg.goto('file:///home/claude/w/pdf/r02.html');pg.emulate_media(media='print');pg.wait_for_timeout(800)
    print(pg.evaluate('''()=>[...document.querySelectorAll('.pg')].map(P=>{const R=P.querySelector('.rows');let best=8;for(let f=6.5;f<=13;f+=.05){P.style.setProperty('--f',f+'pt');let H=[...R.children].reduce((a,e)=>a+e.getBoundingClientRect().height,0)+(R.children.length-1)*9.1;let ov=[...P.querySelectorAll('.b')].some(e=>e.scrollWidth>e.clientWidth+1);if(H<=R.parentElement.clientHeight-130&&!ov)best=f;else break}P.style.setProperty('--f',best+'pt');const bs=[...P.querySelectorAll('.b')].map(e=>e.getBoundingClientRect()).filter(q=>q.height>q.width*1.05).length;return [best.toFixed(1),'rows',R.scrollHeight,R.clientHeight,'tall',bs]})'''))
    pg.pdf(path=sys.argv[1],prefer_css_page_size=True,print_background=True);br.close()
