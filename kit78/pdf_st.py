# python3 kit78/pdf_st.py <dump_st.json> <แพตช์.json> "หัวเรื่อง" out.pdf key …  → PDF ตัวอย่างกล่อง "สรุปข้อ" ของ MEQ/OSCE (ฟอนต์ /tmp/fs แบบ pdf_ac.py)
import json,base64,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
D=json.load(open(sys.argv[1]));X=json.load(open(sys.argv[2]));title,out,keys=sys.argv[3],os.path.abspath(sys.argv[4]),sys.argv[5:]
s=open(R+'parts/pdf_L26.py',encoding='utf-8').read();ns={'__name__':'x','__file__':R+'parts/pdf_L26.py'}
i=s.index('def ff(');j=s.index("h=[f'<html>");ns.update(json=json,base64=base64,os=os,F='/tmp/fs/');exec(s[i:j],ns)
css,sec=ns['css'].replace('page-break-inside:auto','page-break-inside:avoid')+'.q{page-break-after:always}.q:last-child{page-break-after:auto}',ns['sec']
li=lambda x:'<ul>'+''.join(f'<li>{y}</li>' for y in x)+'</ul>'
h=[f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>']
for k in keys:
    q=dict(D[k]);old=q.get('summary') or [];q.update(X[k]);st,ro,n=k.split('|')
    h.append(f'<div class="q"><h1>{title}</h1><div class="sub">{"OSCE · สถานีมีอาจารย์" if q.get("ex") else "MEQ · ข้อเขียน"} · ตัวอย่างเฉลยท้ายข้อ</div><span class="num">{st} {ro} ข้อ {n}</span><div class="stem">{q["stem"]}</div>')
    h.append(sec('คำตอบ (ของเดิม ไม่แก้)',li(x['ans'] for p in q['parts'] for x in p['subs'])))
    h.append(sec('ประเด็นสำคัญของข้อนี้',q['interp'])+sec('ทำไมคำตอบเป็นแบบนี้',q['why'],'yel')+sec('จุดที่ทำผิดบ่อยในสถานี' if q.get('ex') else 'คำตอบอื่นที่มักเขียน ทำไมผิด',li(q['wrong'])))
    h.append(sec('ระวังกับดัก',q['trap'])+sec('สรุปความรู้จากข้อนี้',li(q['summary']))+sec('ช่วยจำ',q['mnemonic'])+sec('อ้างอิง',q['guide'])+sec('ความเห็น',q['opinion'])+sec('คำถามต่อยอดที่อาจออก',li(q['variants'])))
    h.append(sec('ช่องสรุปของเดิม (เทียบให้ดู)',li(old))+'</div>')
open('/tmp/q.html','w',encoding='utf-8').write(''.join(h)+'</body></html>')
os.system(f'google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="{out}" /tmp/q.html 2>/dev/null')
