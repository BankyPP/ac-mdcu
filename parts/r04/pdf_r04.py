"""PDF ตัวอย่างเฉลย Unit R04 แบบเดียวกับ kit78/pdf_ac.py: python3 parts/r04/pdf_r04.py out.pdf OSCE:71 MEQ:63 …  (ฟอนต์ใน /tmp/fs ดูหัวไฟล์ pdf_ac.py)"""
import json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def QB(t):
    s=(R/f'data_subspe/unit_R04-{t}.js').read_text(encoding='utf-8');i=s.index('W.UNIT.push(')+12
    return {q['n']:q for q in json.JSONDecoder().raw_decode(s[i:])[0]['QB']}
D={};K=[]
for a in sys.argv[2:]:
    t,n=a.split(':');q=dict(QB(t)[int(n)]);q['key']='Unit (โจทย์ใหม่)';q['gray']=''
    if q.get('img'):
        import base64
        for k in [q['img']] if isinstance(q['img'],str) else q['img']:
            q['stem']+=f'<br><img style="display:block;margin:6px 0;max-height:75mm;max-width:100%" src="data:image/jpeg;base64,{base64.b64encode((R/"img"/(k+".jpg")).read_bytes()).decode()}">'
        q['stem']+=f'<div style="font-size:11px;color:#666">{q.get("imgFull") or q.get("imgNote") or ""}</div>'
    k=f'Unit {t}|R04|{n}';D[k]=q;K.append(k)
json.dump(D,open('/tmp/r04pdf.json','w'),ensure_ascii=False)
src=(R/'kit78/pdf_ac.py').read_text(encoding='utf-8').replace('ข้อสอบเก่า MCQ · ตัวอย่างเฉลยให้ตรวจ','Unit round แบบเลือกตอบ · ตัวอย่างเฉลย')
sys.argv=['x','/tmp/r04pdf.json','Subspe Sx MDCU · R04 OSCE + MEQ (2)',sys.argv[1],*K]
exec(compile(src,str(R/'kit78/pdf_ac.py'),'exec'),{'__file__':str(R/'kit78/pdf_ac.py'),'__name__':'x'})
