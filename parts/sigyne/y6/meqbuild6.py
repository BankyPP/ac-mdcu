# รวม parts/sigyne/y6/meq_*.json → si/data_obgyn/meq_b2.js (SI134) · รันจาก root ของ repo
import json,glob,re
L=[c for f in sorted(glob.glob('parts/sigyne/y6/meq_M*.json')) for c in json.load(open(f))]
L.sort(key=lambda c:(c['ro'],1 if c.get('sa') else 0,int(re.sub(r'\D','',c['orig']) or 0)));s=set()
for c in L:
    c['sty']='seq' if c.get('sa') else 'case';k=(c['ro'],c['orig']);assert k not in s,k;s.add(k)
    if k==('Ro404','SEQ 3'): c['parts'][0]['img']=['gmp134_404_cervix'];c['stem']=c['stem'].replace('Speculum examination is shown in the picture in the question file (page 40).','Speculum examination is shown in the picture.')
open('si/data_obgyn/meq_b2.js','w').write('/* SI134 MEQ/SEQ (Gyne) — สร้างด้วย parts/sigyne/y6/meqbuild6.py ห้ามแก้มือ · sty: case = Case (MEQ) · seq = Long answer (SEQ) */\nQB.push(\n'+',\n'.join(json.dumps(c,ensure_ascii=False) for c in L)+'\n);\n')
print(len(L),'ข้อ',sum(len(p['subs']) for c in L for p in c['parts']),'ข้อย่อย',[f"{c['ro']} {c['orig']}" for c in L])
