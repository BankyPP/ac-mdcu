import sys,os,json,re,glob,importlib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);R=os.path.join(D,'../..')
import morn_lib as L
for m in sorted(glob.glob(D+'/morn_[a-z].py')): importlib.import_module(os.path.basename(m)[:-3])
L.OUT.sort(key=lambda c:int(re.match(r'\d+',c['orig'][4:])[0]))
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s)).replace('&lt;','<').strip()
for c in L.OUT:
    s=json.dumps(c,ensure_ascii=False)
    x=sum(len(T(y)) for f in ('interp','why','wrong','trap','summary') for y in (c[f] if isinstance(c[f],list) else [c[f]]))
    print(c['orig'],c['k'],'parts',len(c['parts']),'subs',sum(len(p['subs']) for p in c['parts']),'รวม',x)
json.dump({c['rid']:{f:c[f] for f in L.EX[c['orig'][4:]]} for c in L.OUT},open('/tmp/mr.json','w'),ensure_ascii=False)
json.dump({c['rid']:c for c in L.OUT},open('/tmp/mrA.json','w'),ensure_ascii=False)
if os.system(f'python3 {R}/kit78/gate_st.py /tmp/mrA.json /tmp/mr.json'): sys.exit(1)
open(R+'/data_obgyn/morn_meq_r02.js','w',encoding='utf-8').write('/* AUTO จาก parts/r02/morn_build.py — เคสเต็ม R02 ข้อ 10–31 สำหรับ Morning MEQ (ข้อ 11 รวมกับข้อ 28 เพราะเป็นผู้ป่วยคนเดียวกัน) */\nQB.push(\n'+',\n'.join(json.dumps(c,ensure_ascii=False) for c in L.OUT)+'\n);\n')
