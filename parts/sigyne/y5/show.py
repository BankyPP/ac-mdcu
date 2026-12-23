# python3 parts/sigyne/y5/show.py <batch>  → พิมพ์ตระกูลข้อทั้ง batch (ข้อหลัก + พี่น้อง)
import json,sys,re
D='parts/sigyne/y5/';A=json.load(open('/tmp/all_gy.json'));B=json.load(open(D+'batches5.json'))[sys.argv[1]]
if len(sys.argv)>2: a,b=map(int,sys.argv[2].split('-')); B=B[a-1:b]
T=lambda x:re.sub(r'<[^>]+>',' ',x or '');L='ABCDEFGH'
def one(k,full=True):
    q=A[k];print(('### ' if full else '   ↳ พี่น้อง ')+k);print('S:',T(q['stem']))
    for i,o in enumerate(q['opts']): print(' ','*' if i==q['ans'] else ' ',L[i]+'.',T(o))
    n=q['notes'];m=re.search(r'\(เฉลย\) — ตัวพิมพ์: (.*?)(?:<br>ที่ปรับในเว็บ|$)',n,re.S)
    print('เฉลยในไฟล์รวม:',T(m[1])[:1300] if m else T(n)[:900]);print('ปรับ:',T(n.split('ที่ปรับในเว็บ:')[-1])[:300]); print('kimg:',' '.join(q['kimg']),'img:',q.get('img'))
for i,f in enumerate(B,1):
    print(f'\n===== ตระกูล {i}/{len(B)}'); one(f['main'])
    for s in f['sib']: one(s['key'],False); print('   ช้อยที่ข้อหลักไม่มี:',s['new'])
