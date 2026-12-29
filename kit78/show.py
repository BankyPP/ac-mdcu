# python3 kit78/show.py <dump.json> <key> …   → โจทย์ + เฉลยเดิมทุกช่องแบบย่อ พร้อมบอกว่าขาดกี่ตัวอักษร (ใช้ก่อนเติมความรู้ตาม LENGTH_RULE.md)
import json,re,sys,os
RU=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tools/len_rule.json')))
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
A=json.load(open(sys.argv[1]))
for k in sys.argv[2:]:
  q=A[k];w=q.get('wrong') or {};S=lambda x:sum(len(T(i)) for i in x);c=len(T(q['interp']))+len(T(q['why']))+S(w.values())+len(T(q['trap']))+S(q['summary'])
  print(f"\n### {k} | รวม {c} ขาด {max(0,RU['core'][0]-c)} · ช่วยจำ {len(T(q.get('mnemonic')))} · ความเห็น {len(T(q.get('opinion')))} · โจทย์ใหม่ {S(q.get('variants') or [])} | img {q.get('img')}")
  print('S:',T(q['stem']),'|',' / '.join(('*' if i==q['ans'] else '')+'ABCDEFGH'[i]+' '+T(o) for i,o in enumerate(q['opts'])));print('KEY:',T(q.get('key'))[:120])
  print('I:',q['interp']);print('Y:',q['why']);[print(' '+x+':',T(y)) for x,y in w.items()];print('T:',T(q['trap']));[print(f' s{i}',T(x)) for i,x in enumerate(q['summary'])]
  print('O:',T(q['opinion']));print('M:',T(q.get('mnemonic')));print('G:',T(q.get('guide')));[print(f' v{i}',T(x)) for i,x in enumerate(q['variants'])]
