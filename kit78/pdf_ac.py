# PDF ตัวอย่างข้อสอบเก่า (ใช้ได้ทุกวอร์ด · หัวข้อ Kanit เนื้อหา Sarabun)
# ฟอนต์: mkdir -p /tmp/fs && cd /tmp/fs && npm pack -s @fontsource/kanit @fontsource/sarabun && for t in *.tgz; do tar xzf $t && mv package ${t%%-[0-9]*}; done
# ใช้: python3 kit78/pdf_ac.py /tmp/all_ped.json "Ped Y4 · MDCU78" out.pdf 'MDCU78|RoB|46' …   (dump ใหม่หลัง build ก่อน เพื่อให้ได้เฉลยล่าสุด)
import json,base64,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
D=json.load(open(sys.argv[1]));title,out,keys=sys.argv[2],os.path.abspath(sys.argv[3]),sys.argv[4:]
s=open(R+'parts/pdf_L28.py',encoding='utf-8').read()
ns={'__name__':'x','__file__':R+'parts/pdf_L28.py'}
F='/tmp/fs/'
i=s.index('def ff(');j=s.index("h=[f'<html>");ns.update(json=json,base64=base64,os=os,F=F);exec(s[i:j],ns)
css,sec,L=ns['css'].replace('page-break-inside:auto','page-break-inside:avoid'),ns['sec'],'ABCDEFGH'
h=[f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>']
for k in keys:
    q=D[k];a=q['ans'];st,ro,n=k.split('|')
    li=lambda x:'<ul>'+''.join(f'<li>{y}</li>' for y in x)+'</ul>'
    h.append(f'<div class="q"><h1>{title}</h1><div class="sub">ข้อสอบเก่า MCQ · ตัวอย่างเฉลยให้ตรวจ</div>')
    h.append(f'<span class="num">{st} {ro} ข้อ {n}</span><span class="tag">เฉลย {L[a]}</span><span class="tag">คีย์ในไฟล์: {q["key"].split(" (")[0]}</span>')
    h.append(f'<div class="stem">{q["stem"]}</div><ol class="op">'+''.join(f'<li class="{"ok" if i==a else ""}">{o}</li>' for i,o in enumerate(q['opts']))+'</ol>')
    h.append(sec('ตีความโจทย์',q['interp'])+sec(f'ทำไมตอบ {L[a]}',q['why'],'yel'))
    h.append(sec('ช้อยอื่นผิดเพราะ','<div class="wr">'+''.join(f'<p><b>{c}.</b> {v}</p>' for c,v in sorted(q['wrong'].items()))+'</div>'))
    h.append(sec('จุดหลอก',q['trap'])+sec('สรุป',li(q['summary']))+sec('ความเห็น',q['opinion'])+sec('ทริคจำ',q['mnemonic'])+sec('อ้างอิง',q['guide'])+sec('โจทย์แบบอื่น',li(q['variants'])))
    h.append(sec('ข้อความในไฟล์',f'<div class="notes">{q.get("gray") or ""}<br>{q.get("notes") or ""}</div>'))
    im=[p for x in (q.get('kimg') or []) for p in [next((R+d+x+'.jpg' for d in ('img/','si/img/') if os.path.exists(R+d+x+'.jpg')),None)] if p]
    if im:h.append(sec('รูปจากไฟล์คีย์',''.join(f'<img style="display:block;margin:4px 0;max-width:100%;max-height:85mm;border:1px solid #ccc;border-radius:4px" src="data:image/jpeg;base64,{base64.b64encode(open(x,"rb").read()).decode()}">' for x in im)))
    h.append('</div>')
open('/tmp/q.html','w',encoding='utf-8').write(''.join(h)+'</body></html>')
CH=next((c for c in ['google-chrome','chromium']+__import__('glob').glob(os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome'))+__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') if __import__('shutil').which(c)),'google-chrome')
os.system(f'{CH} --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="{out}" /tmp/q.html 2>/dev/null')
