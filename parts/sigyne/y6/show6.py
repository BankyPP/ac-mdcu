# python3 parts/sigyne/y6/show6.py <batch> [a-b] → ตระกูลข้อ (ข้อหลัก + พี่น้อง) · ข้อหลักเดิมที่มีเฉลยแล้วพิมพ์เฉลยให้ด้วย
import json,sys,re,glob
D='parts/sigyne/y6/';A=json.load(open('/tmp/all_gy.json'));B=json.load(open(D+'batches6.json'))[sys.argv[1]];E={}
for f in glob.glob('parts/explain/si_data_obgyn/zq*.json'): E.update(json.load(open(f)))
if len(sys.argv)>2: a,b=map(int,sys.argv[2].split('-'));B=B[a-1:b]
T=lambda x:re.sub(r'<[^>]+>',' ',x or '').replace('  ',' ');L='ABCDEFGH'
def one(k,h,lean=False):
    q=A[k];print(h+k);print('S:',T(q['stem']))
    for i,o in enumerate(q['opts']): print(' ','*' if i==q['ans'] else ' ',L[i]+'.',T(o))
    n=q['notes'];m=re.search(r'\(เฉลย\) — ตัวพิมพ์: (.*?)(?:<br>ที่ปรับในเว็บ|$)',n,re.S)
    if 'SI134' in k: print('ไฟล์:',T(n.split('ที่ปรับในเว็บ:')[0])[:2600])
    elif lean: print('ไฟล์ (หมายเหตุ/บันทึก):',T(' '.join(re.findall(r'<br>(?:หมายเหตุในไฟล์|บันทึกท้ายเฉลย).*?(?=<br>|$)',n)))[:500])
    else: print('เฉลยในไฟล์:',T(m[1])[:1300] if m else '')
    print('ปรับ:',T(n.split('ที่ปรับในเว็บ:')[-1])[:420])
    if 'SI134' in k or q.get('img'): print('kimg:',' '.join(q['kimg']),'img:',q.get('img'))
for i,f in enumerate(B,1):
    k=f['main'];print(f'\n===== ตระกูล {i}/{len(B)}'+(' [ข้อหลักมีเฉลยแล้ว → S() พี่น้องเท่านั้น]' if f['old'] else ''));one(k,'### ')
    if f['old']: print('เฉลยเดิม why:',T(E[k]['why']));print('interp:',T(E[k]['interp']));print('opinion:',T(E[k]['opinion']))
    for s in f['sib']:
        one(s['key'],'   ↳ พี่น้อง ',True)
        if s['new']: print('   ช้อยที่ข้อหลักไม่มี:',s['new'])
    for n,sc in f.get('near',[]):
        q=A[n];print(f'   ≈ ใกล้เคียง ({sc}) {n}',('[มีเฉลยแล้ว] ' if n in E else ''),T(q['stem'])[:200],'→',q['opts'][q['ans']],'|',' / '.join(o[:50] for i,o in enumerate(q['opts']) if i!=q['ans']))
