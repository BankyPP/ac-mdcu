# python3 kit78/nocase.py <dump> ["<key prefix>"] [-n]  → ข้อ MCQ ที่โจทย์ไม่มีผู้ป่วยและอาจทำเป็นเคสได้ (ไม่นับข้อถามความรู้แบบ Which of the following · ดู CASE_RULE.md) · -n = นับอย่างเดียว
import glob,json,os,re,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');PT={}
for f in glob.glob(R+'/parts/imgstem/*.json'):
  for e in json.load(open(f)):
    if e.get('b')=='QB' and e.get('old') is not None:PT.setdefault(e['k'],[]).append((e['old'],e['new']))
def web(q):  # โจทย์ที่เห็นบนเว็บจริง = stem ใน data + แพตช์ parts/imgstem
  s=q.get('stem') or ''
  for o,n in PT.get('|'.join(str(x if x is not None else '') for x in (q.get('set'),q.get('ro'),q.get('file'),q.get('page'),q.get('orig'),s[:48])),[]):s=s.replace(o,n)
  return s
C=re.compile(r"\b(year-old|years? old|years of age|month-old|week-old|weeks-old|day-old|hour-old|m[ae]n|wom[ae]n|boys?|girls?|males?|females?|patients?|infants?|neonates?|newborns?|child|children|adults?|elderly|teenagers?|adolescents?|toddlers?|primigravida|multigravida|gravida|G\d+P?\d*|mothers?|couple|pregnant|baby|babies|prisoners?|workers?|students?|farmers?)\b",re.I)
KN=re.compile(r"which (one |two )?of the following|which (statement|option|one|pair|combination)|\b(NOT|EXCEPT|LEAST|INCORRECT|FALSE)\b|what is the (definition|normal)|\bdefin",re.I)  # ถามความรู้ = ไม่ต้องเป็นเคส (ผู้ใช้แก้ 29 ธ.ค. 16:03)
def nocase(stem):
  t=re.sub('<[^>]+>','',stem or '');return not C.search(t) and not KN.search(t)
if __name__=='__main__':
  a=[x for x in sys.argv[1:] if x!='-n'];A=json.load(open(a[0]));p=a[1] if len(a)>1 else ''
  K=[k for k in A if k.startswith(p)];N=[k for k in K if nocase(web(A[k]))]
  if '-n' not in sys.argv:
    for k in N:print(k,'·',re.sub('<[^>]+>','',web(A[k]))[:140])
  print(f'ควรดูว่าทำเป็นเคสได้ไหม {len(N)}/{len(K)} ข้อ')
