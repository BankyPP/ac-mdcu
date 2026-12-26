"""ใช้ร่วมกันใน gate_case_stem.py และ tools/station_case_build.py: "=" ในแพตช์ station_case = ใช้เคส/คำถามเดิมของข้อนั้น (เฉพาะที่เป็นประโยคข้อสอบเต็มอยู่แล้ว)"""
import re
def keep(q,v):
    S=[s for p in q['parts'] for s in p['subs']];v=dict(v);n=0;o=[]
    if v.get('c')=='=':v['c']=re.sub(r'(<br>\s*)+$','',(q.get('stem') or '').strip())
    for x in v['s']:
        n=n+1 if isinstance(x,str) else max(n,x[1])
        if x=='=' and n<=len(S):x=re.sub(r'^\s*(?:(?:SA )?\d+\.\d+|\(?\d+\)|\d+\.)\s*','',S[n-1]['q']).strip()
        o.append(x)
    v['s']=o;return v
