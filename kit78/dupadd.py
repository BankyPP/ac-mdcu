# python3 kit78/dupadd.py <dump> <src_len/ชุด_NN …>  → เตือนข้อความที่เติมแล้วซ้ำกับเฉลยเดิมของข้อเดียวกัน (≥16 ตัวอักษรติดกัน) — แก้เป็นความรู้ใหม่
import json,re,sys,subprocess
from difflib import SequenceMatcher as M
A=json.load(open(sys.argv[1]));T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s)).replace('&lt;','<').replace('&gt;','>')
def lcs(a,b):m=M(None,a,b,autojunk=False).find_longest_match(0,len(a),0,len(b));return a[m.a:m.a+m.size].strip()
for n in sys.argv[2:]:
  subprocess.run(['python3',f'kit78/src_len/{n}.py'],check=True)
  for k,a in json.load(open('/tmp/add.json')).items():
    q=A[k];W=q.get('wrong') or {}
    body=' | '.join([T(q['interp']),T(q['why']),T(q['trap'])]+[T(x) for x in q['summary']])
    for L,t in a.get('w',{}).items():
      d=lcs(T(t),T(W[L]))
      if len(d)>=12:print(f'{k} · ช้อย {L}: "{d}"')
    for c in ['y']+list(range(len(a.get('s',[])))):
      t=a.get('y','') if c=='y' else a['s'][c]
      d=lcs(T(t),body)
      if len(d)>=20:print(f'{k} · {"why" if c=="y" else "สรุปใหม่ "+str(c+1)}: "{d}"')
    if 'o' in a:
      d=lcs(T(a['o']),T(q['opinion']))
      if len(d)>=14:print(f'{k} · ความเห็น: "{d}"')
