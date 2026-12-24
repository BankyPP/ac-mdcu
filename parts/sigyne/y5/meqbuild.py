# รวม parts/sigyne/y5/meq_*.json → si/data_obgyn/meq_b1.js (SI133) · รันจาก root ของ repo
import json,glob,re
L=[c for f in sorted(glob.glob('parts/sigyne/y5/meq_*.json')) for c in json.load(open(f))]
def k(c): return (c['ro'],1 if c.get('sa') else 0,int(re.sub(r'\D','',c['orig']) or 0))
L.sort(key=k);s=set()
for c in L:
    c['sty']='seq' if c.get('sa') else 'case'; key=(c['ro'],c['orig']); assert key not in s,key; s.add(key)
open('si/data_obgyn/meq_b1.js','w').write('/* SI133 MEQ/SEQ (Gyne) — สร้างด้วย parts/sigyne/y5/meqbuild.py ห้ามแก้มือ · sty: case = Case (MEQ) · seq = Long answer (SEQ) · form = Short answer (Formative) จากไฟล์ชื่อขึ้นต้น Form */\nQB.push(\n'+',\n'.join(json.dumps(c,ensure_ascii=False) for c in L)+'\n);\n')
print(len(L),'ข้อ',sum(len(p['subs']) for c in L for p in c['parts']),'ข้อย่อย',[f"{c['ro']} {c['orig']}" for c in L])
