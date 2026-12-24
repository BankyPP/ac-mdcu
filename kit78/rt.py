# เครื่องมือแก้เฉพาะจุดบนเฉลยเดิม (ไม่เขียนใหม่ทั้งข้อ) — ใช้: from rt import *; load('/tmp/all_ob_new.json'); g(key,'RTCOG …'); r(key,'why','ข้อความเดิม','ข้อความใหม่'); save('data_obgyn','zqZ_01')
# r: field เป็น why/interp/trap/opinion/guide/mnemonic · 'wrong.B' · 'summary.3' · 'variants.0' — ข้อความเดิมต้องพบครั้งเดียว · g: ใส่แหล่งไว้หน้าสุดของ guide
import json,os
A={};P={}
def load(p):A.update(json.load(open(p)))
def _f(k,f):
  if k not in A:raise SystemExit('ไม่มีข้อ '+k)
  return P.setdefault(k,{}).setdefault(f,json.loads(json.dumps(A[k][f])))
def r(k,f,old,new):
  b,_,i=f.partition('.');c=_f(k,b)
  if i:i=int(i) if i.isdigit() else i
  s=c[i] if i!='' else c
  if s.count(old)!=1:raise SystemExit(f'{k} {f}: พบ {s.count(old)} ครั้ง → {old[:60]}')
  s=s.replace(old,new)
  if i!='':c[i]=s
  else:P[k][b]=s
def g(k,src):
  s=_f(k,'guide');P[k]['guide']=src+'; '+s
def save(d,n):
  p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','parts/explain',d,n+'.json')
  json.dump(P,open(p,'w'),ensure_ascii=False,indent=1);print(n,len(P),'ข้อ')
