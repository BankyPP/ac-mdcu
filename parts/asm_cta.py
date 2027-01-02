# python3 parts/asm_cta.py [--all]  → รวม parts/cta_quiz/<cta>_*.json เป็น data_obgyn/unit_<cta>-CTA.js (แท็บ Quiz ในหน้า CTA นั้น)
# ขึ้นเฉพาะ CTA ที่ครบ: ทุกประเด็นในแผนถูกถามตรง ≥ 1 ข้อ · จำนวนข้อหาร 50 ลงตัว · โจทย์ไม่ซ้ำ
import json,glob,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';tot=0;bad=0
for pf in sorted(glob.glob(R+'parts/cta_quiz/plan/*.json')):
  p=json.load(open(pf));c=p['id'];Q=sorted([q for f in sorted(glob.glob(R+f'parts/cta_quiz/{c}_*.json')) for q in json.load(open(f))],key=lambda q:q['n'])
  cov={}
  for q in Q:
    for x in q['pts']:cov.setdefault(x,[]).append(q['n'])
  miss=[x['id']+' '+x['t'] for x in p['points'] if x['id'] not in cov];st=[q['stem'] for q in Q];e=[]
  if miss:e.append(f'ยังไม่ถาม {len(miss)}/{len(p["points"])} ประเด็น: '+' | '.join(miss[:6]))
  if not Q or len(Q)%50:e.append(f'{len(Q)} ข้อ ไม่ลง 50')
  if [q['n'] for q in Q]!=list(range(1,len(Q)+1)):e.append('เลขข้อไม่เรียง')
  if len(set(st))<len(st):e.append('โจทย์ซ้ำ')
  if e:print('⏳',c,p['title'],' · '.join(e));continue
  json.dump({x['id']:{'row':x['r'],'t':x['t'],'q':cov[x['id']]} for x in p['points']},open(R+f'parts/cta_quiz/PLAN_{c}.json','w'),ensure_ascii=False,indent=1)
  out=sum(q['out'] for q in Q)
  for q in Q:
    for k in('pts','out'):q.pop(k,None)
  u=dict(id=c+'-CTA',tab='CTA',only='CTA',cta=c,ctaSrc=p['src'],title='CTA · '+p['title'],short=p['short'],parts=p.get('parts') or [],slideOrd=[q['n'] for q in Q],QB=Q)
  open(R+f'data_obgyn/unit_{c}-CTA.js','w').write('/* แท็บ Quiz ของ CTA · ห้ามแก้ไฟล์นี้ตรง ๆ → kit78/src_cta/*.py → python3 parts/asm_cta.py */\nW.UNIT.push('+json.dumps(u,ensure_ascii=False)+');\n')
  tot+=len(Q);print('✅',c,p['title'],len(Q),'ข้อ ·',len(p['points']),'ประเด็น ถามตรงครบ · เกินไฟล์',out)
print('รวม',tot,'ข้อ')
