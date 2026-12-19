#!/usr/bin/env python3
"""ประกอบ data_subspe/unit_<L>.js สำหรับบทที่เขียนใหม่ทั้งบท (L24, L29 · 28 พ.ย./7 ธ.ค. 2026)
ข้อ = parts/fill/<l>_r*.json (สร้างด้วย parts/<l>_common.py) · ans/tags กำหนดล่วงหน้าใน parts/<L>_orig.json (จาก parts/PLAN_<L>.json)
python3 parts/asm_unit.py L24 [--partial]   (รันจาก root ของ repo) · --partial = ใส่เฉพาะข้อที่เขียนแล้ว"""
import glob,json,re,sys
L=sys.argv[1]; l=L.lower(); partial='--partial' in sys.argv
meta=json.load(open(f'parts/{L}_orig.json',encoding='utf-8'))
O={q['n']:q for q in meta['QB']}; N=len(O)
Q={}
for f in sorted(glob.glob(f'parts/fill/{l}_r*.json')):
    for k,v in json.load(open(f,encoding='utf-8')).items():
        assert int(k) not in Q,(k,f); v['n']=int(k); Q[int(k)]=v
esc=lambda s: re.sub(r'<(?![a-zA-Z/])','&lt;',s)
def E(o):
    if isinstance(o,str): return esc(o)
    if isinstance(o,list): return [E(x) for x in o]
    if isinstance(o,dict): return {k:E(v) for k,v in o.items()}
    return o
BAD=('นอกสไลด์','ถ้าโจทย์','คนนี้','ผู้ป่วยรายนี้','รายเดียวกัน','จะถูกถ้าถาม','ในบทนี้','นักศึกษา')
order=['n','stem','img','opts','ans','notes','kimg','src','tags','interp','why','wrong','trap','summary','opinion','mnemonic','guide','variants']
QB=[];err=[]
for n in range(1,N+1):
    if n not in Q:
        if partial: continue
        err.append((n,'ยังไม่มีข้อ')); continue
    q=E(Q[n])
    try:
        assert q['ans']==O[n]['ans'],(n,'ans ต้องตรงแผน',q['ans'],O[n]['ans'])
        assert len(q['opts'])==5 and set(q['wrong'])==set('ABCDE')-{'ABCDE'[q['ans']]},(n,'wrong keys')
        Ls=[len(x) for x in q['opts']]; a=q['ans']
        assert Ls[a]<max(Ls[i] for i in range(5) if i!=a),(n,'ช้อยถูกยาวสุด/เท่า',Ls)
        blob=json.dumps({k:v for k,v in q.items() if k!='notes'},ensure_ascii=False)
        for b in BAD: assert b not in blob,(n,'BAD',b)
        assert not re.search(r'ดูข้อ \d|\(ข้อ \d',blob),(n,'ref')
        assert not re.search(r'\b(lectures?|slides?|class|students?)\b',q['stem']+' '.join(q['opts']),re.I),(n,'stem/opts พูดถึง lecture/slide/class/student')
        for k in ('mnemonic','guide','opinion','interp','why','trap'): assert q.get(k),(n,k)
        for c,w in q['wrong'].items(): assert ('จะถูกถ้า' in w) or ('ไม่มีสถานการณ์ใด' in w) or ('ข้อความถูก' in w),(n,'wrong',c)
        for im in q['kimg']:
            p=im.split('_p')[1]; lab='ชีทหน้า' if im.startswith(f'{l}s_') else 'สไลด์หน้า'
            assert f'{lab} {p} ' in q['notes'],(n,'notes ต้องยกครบทุกหน้าใน kimg',im)
        assert 'ลายมือ' in q['notes'] and 'สัญลักษณ์คณะ' in q['notes'],(n,'notes ต้องบอกลายมือ + สัญลักษณ์คณะ')
        assert q['why'].rstrip().endswith('</b>'),(n,'why ต้องจบด้วยคำบนสไลด์ตัวหนา')
        for p in re.findall(r'สไลด์(?:หน้า)? ?(\d+)',q['why']+q['opinion']): assert f"{l.replace('.','')}_p{p}" in q['kimg'],(n,'why/opinion อ้างสไลด์หน้าที่ไม่อยู่ใน kimg',p)
        for p in re.findall(r'ชีทหน้า (\d+)',q['why']+q['opinion']): assert f'{l}s_p{p}' in q['kimg'],(n,'why/opinion อ้างชีทหน้าที่ไม่อยู่ใน kimg',p)
        assert 5<=len(q['summary'])<=7 and 3<=len(q['variants'])<=4,(n,'S/V count')
    except AssertionError as e: err.append(e.args[0]); continue
    QB.append({k:q[k] for k in order if k in q}|{k:v for k,v in q.items() if k not in order})
if err:
    for e in err[:40]: print('✗',e)
    print('ERR',len(err)); sys.exit(1)
dist={}
for q in QB: k='ABCDE'[q['ans']]; dist[k]=dist.get(k,0)+1
U={k:v for k,v in meta.items() if k not in('QB','head')}|{"QB":QB}
open(f'data_subspe/unit_{L}.js','w',encoding='utf-8').write(meta['head']+'\nW.UNIT.push('+json.dumps(U,ensure_ascii=False)+');\n')
print(json.dumps({"written":len(QB),"of":N,"dist":dist},ensure_ascii=False))
