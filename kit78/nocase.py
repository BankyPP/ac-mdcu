# python3 kit78/nocase.py <dump> ["<key prefix>"] [-n]  → ข้อ MCQ ที่โจทย์ไม่มีคำบอกว่ามีผู้ป่วย (ดู CASE_RULE.md) · -n = นับอย่างเดียว
import json,re,sys
C=re.compile(r"\b(year-old|years? old|years of age|month-old|week-old|weeks-old|day-old|hour-old|m[ae]n|wom[ae]n|boys?|girls?|males?|females?|patients?|infants?|neonates?|newborns?|child|children|adults?|elderly|teenagers?|adolescents?|toddlers?|primigravida|multigravida|gravida|G\d+P?\d*|mothers?|couple|pregnant|baby|babies|prisoners?|workers?|students?|farmers?)\b",re.I)
def nocase(stem):return not C.search(re.sub('<[^>]+>','',stem or ''))
if __name__=='__main__':
  a=[x for x in sys.argv[1:] if x!='-n'];A=json.load(open(a[0]));p=a[1] if len(a)>1 else ''
  K=[k for k in A if k.startswith(p)];N=[k for k in K if nocase(A[k].get('stem'))]
  if '-n' not in sys.argv:
    for k in N:print(k,'·',re.sub('<[^>]+>','',A[k]['stem'])[:140])
  print(f'ไม่มีผู้ป่วยในโจทย์ {len(N)}/{len(K)} ข้อ')
