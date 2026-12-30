# python3 kit78/showk.py <dump> <prefix> <ตำแหน่ง เช่น 0,1,5> → ย่อกว่า showc ครึ่งหนึ่ง (ใช้คู่ dq_left.py)
# python3 kit78/showc.py <dump> <key prefix> <start> <n>  → แบบย่อ อ่านน้อยลงครึ่งหนึ่ง: ความเห็น/โจทย์ใหม่/ช่วยจำเห็นเฉพาะข้อที่ยังสั้นกว่ากฎ (เลขท้าย = ต้องเติมอีกกี่ตัว)
import json,re,sys,os
RU=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tools/len_rule.json')))
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
A=json.load(open(sys.argv[1]));K=[k for k in A if k.startswith(sys.argv[2])];L=[int(x) for x in sys.argv[3].split(',')];K=[K[i] for i in L];a=0;sys.argv.append('99');S=lambda x:sum(len(T(i)) for i in x)
for k in K[a:a+int(sys.argv[4])]:
  q=A[k];w=q.get('wrong') or {};c=len(T(q['interp']))+len(T(q['why']))+S(w.values())+len(T(q['trap']))+S(q['summary']);v=q.get('variants') or [];n=RU['core'][0]-c
  print(f"\n### {k} ขาด {n}");print('S:',T(q['stem'])[:420],'|',' / '.join(('*' if i==q['ans'] else '')+'ABCDEFGH'[i]+' '+T(o) for i,o in enumerate(q['opts'])),'| img' if q.get('img') else '')
  print('Y:',T(q['why'])[:520]);[print(' '+x+':',T(y)[:125]) for x,y in w.items()];print('T:',T(q['trap'])[:110]);[print(f' s{i}',T(x)[:105]) for i,x in enumerate(q['summary'])]
  o=len(T(q['opinion']));m=len(T(q.get('mnemonic')));z=S(v)
  if o<205:print(f'O({205-o}):',T(q['opinion'])[-110:])
  if m<62:print(f'M({62-m}):',T(q.get('mnemonic')))
  if z<345 or len(v)<4:print(f'V({345-z}):',' ¦ '.join(f'{i} '+T(x) for i,x in enumerate(v)))
