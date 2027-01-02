# python3 tools/check_cta_set.py <ctaId> → ตรวจทั้งชุดก่อน build: ครบประเด็น · A–E · ช้อยถูกยาวสุดกี่ข้อ · โจทย์แบบใหม่ที่มีคำห้อยหลังคำถาม · รายชื่อแหล่งอ้างอิงที่ต้องยืนยัน
import json,glob,re,sys,collections
c=sys.argv[1];q=sorted((x for f in glob.glob(f'parts/cta_quiz/{c}_*.json') for x in json.load(open(f))),key=lambda x:x['n'])
pl={p['id'] for p in json.load(open(f'parts/cta_quiz/plan/{c}.json'))['points']}
print('ข้อ',len(q),'· ประเด็นที่ยังไม่ถูกถามตรง',sorted(pl-{p for x in q for p in x['pts']}))
print('คำตอบ',dict(sorted(collections.Counter('ABCDE'[x['ans']] for x in q).items())))
L=[x['n'] for x in q if len(x['opts'][x['ans']])>max(len(o) for i,o in enumerate(x['opts']) if i!=x['ans'])]
print(f'ช้อยถูกยาวสุด {len(L)}/{len(q)} (ควร ≤ 1/4)',L)
W=r'(อะไร|อย่างไร|ไหม|หรือไม่|เท่าไร|เมื่อไร|ที่ไหน|ใด|กี่คะแนน)'
for x in q:
  for v in x['variants']:
    s=re.sub('<[^>]+>','',v).split(' → ')[0]
    if re.search(W+r' [ก-๙]{2,}[^?]{0,25}$',s):print('อ่านทวน',x['n'],s[-60:])
g=collections.Counter(y for x in q for y in x['guide'].split('; ') if re.match('ACOG|RTCOG|SMFM|RCOG|WHO|CDC|Cochrane|SOGC|ASRA|AAP',y))
print('แหล่งอ้างอิง (เลขเอกสารต้องตรงชื่อเรื่องจริง ไม่แน่ใจให้ค้นยืนยัน):');[print(' ',n,k) for k,n in sorted(g.items())]
