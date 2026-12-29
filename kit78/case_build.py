#!/usr/bin/env python3
"""ทำโจทย์ MCQ ข้อเดิมให้เป็นเคส (kit78/CASE_RULE.md) — python3 kit78/case_build.py <dir เช่น data_obgyn> <dump.json> <src_case/ไฟล์>
อ่าน C = {คีย์ dump: (โจทย์ใหม่ทั้งข้อ, เคสภาษาไทยสั้น ๆ)} หรือ (โจทย์, เคสไทย, "หมายเหตุการแก้คำจดผิด") แล้วสร้าง
 1) parts/imgstem/<slug>.json (old → new · คีย์ความคืบหน้าเดิมไม่เปลี่ยน · รายการเดิมของข้ออื่นคงไว้)
 2) parts/explain/<slug>/zzN_case_<ไฟล์>.json = interp (เคสไทยนำหน้า) + notes (เติม "ที่ปรับในเว็บ" พร้อมถ้อยคำเดิม)
รันซ้ำได้ ไม่เติมซ้ำ · ต้องรันหลังแพตช์ zzL_ ของชุดนั้นลงแล้วและ dump ใหม่ (zzN ทับ zzL ในช่อง interp/notes)"""
import json,os,re,sys,runpy
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');d,dump,src=sys.argv[1:4];slug=d.replace('/','_')
C=runpy.run_path(f'{R}/kit78/src_case/{src}.py')['C'];A=json.load(open(dump));S=lambda x:'' if x is None else str(x)
T=lambda s:re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False));RU=json.load(open(R+'/tools/len_rule.json'))['core']
f=f'{R}/parts/imgstem/{slug}.json';X=json.load(open(f)) if os.path.exists(f) else [];ORIG={}
cnt={};KEY={}
for k,q in A.items():
  u=q.get('ukey') or '|'.join(S(x) for x in (q.get('set'),q.get('ro'),q.get('file'),q.get('page'),q.get('orig'),(q.get('stem') or '')[:48]));cnt[u]=cnt.get(u,0)+1;KEY[k]=(u,cnt[u])
IX={(e.get('b'),e.get('k'),e.get('c')):e for e in X};P={};bad=0;MARK='<br><b>ที่ปรับในเว็บ (โจทย์เป็นเคส 29 ธ.ค. 2026):</b> '
for k,v in C.items():
  if k not in A:print('ไม่พบ',k);bad+=1;continue
  new,th,fix=(list(v)+[''])[:3];q=A[k];u,c=KEY[k];e=IX.get(('QB',u,c))
  if e is None:e={'b':'QB','k':u,'c':c,'old':q['stem']};X.append(e);IX[('QB',u,c)]=e
  e['new']=new
  it=q['interp'];it=it if it.startswith(th) else th+' — '+it
  n=(q.get('notes') or '').split(MARK)[0]
  P[k]={'interp':it,'notes':n+MARK+'เติมเคสผู้ป่วยนำหน้าคำถาม (รายละเอียดผู้ป่วยแต่งเพิ่ม ไม่ได้มาจากไฟล์) คำถามและช้อยคงเดิม'+(' · '+fix if fix else '')+' · โจทย์บนเว็บก่อนปรับ: “'+T(e['old'])+'”'}
  z=len(T(it))+len(T(q['why']))+sum(len(T(x)) for x in (q.get('wrong') or {}).values())+len(T(q['trap']))+sum(len(T(x)) for x in q['summary'])
  if not RU[0]<=z<=RU[1]:print('ความยาวรวมไม่เข้ากฎ',k,z);bad+=1
json.dump(X,open(f,'w'),ensure_ascii=False,indent=1);json.dump(P,open(f'{R}/parts/explain/{slug}/zzN_case_{src}.json','w'),ensure_ascii=False,indent=1)
print('imgstem',len(X),'· แพตช์',len(P),'· ปัญหา',bad)
