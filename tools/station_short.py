#!/usr/bin/env python3
"""เคสสั้นของ MEQ/OSCE (ผู้ใช้สั่ง 28 ธ.ค. 2026 07:39 · ทวทว): ตัวเคสไม่เกิน 3 บรรทัดบนมือถือ (~125 ตัวอักษร อ่านไม่เกิน 10 วิ) · โจทย์ในไฟล์ยาวอยู่แล้ว = ยาวตามไฟล์ได้
parts/station_short/<slug>.json {key: "เคสสั้น"} ทับช่อง c ตอน tools/station_case_build.py เขียน station_case.js (เคสเต็มเดิมยังอยู่ใน parts/station_case)
เพิ่มจากไฟล์ "เลข|ข้อความ" (เลขจาก tools/short_dump.py): python3 tools/station_short.py <slug> ไฟล์.txt …"""
import json,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX=135
def load(s):
    p=f'{R}/parts/station_short/{s}.json';return json.load(open(p,encoding='utf-8')) if os.path.exists(p) else {}
def longok():
    p=f'{R}/parts/station_short/_long.json';return json.load(open(p,encoding='utf-8')) if os.path.exists(p) else {}
def check(s,A):
    """คืนรายการที่ผิด — วอร์ดที่มีฉบับสั้นแล้ว ทุกข้อต้องมี · ยาวเกิน MAX ได้เฉพาะ key ใน _long.json (ไฟล์เขียนเรื่องยาวเอง/รายการอุปกรณ์/GCS สองช่วงเวลา/pathology)"""
    D=load(s);L=set(longok().get(s,[]));b=[]
    if not D:return b
    b+=[f'{k}: ยังไม่มีเคสสั้น' for k in A if k not in D]+[f'{k}: ไม่มี key นี้' for k in D if k not in A]
    for k,c in D.items():
        t=re.sub(r'<[^>]+>',' ',c)
        if len(t)>MAX and k not in L:b.append(f'{k}: เคสยาว {len(t)} (ไม่เกิน {MAX})')
        if len(t)<30 or re.search('[\u0e00-\u0e7f?]',t):b.append(f'{k}: สั้นไป/มีไทย/มีคำถามในเคส')
    return b
if __name__=='__main__':
    s=sys.argv[1]
    if sys.argv[2:]==['--long']:   # ยอมรับข้อที่ยาวเกินตอนนี้ทั้งหมด (อ่านแล้วว่ายาวตามไฟล์จริง)
        L=longok();L[s]=[k for k,c in load(s).items() if len(re.sub(r'<[^>]+>',' ',c))>MAX];json.dump(L,open(f'{R}/parts/station_short/_long.json','w',encoding='utf-8'),ensure_ascii=False,indent=0);print(f'{s} ยาวตามไฟล์ {len(L[s])} ข้อ');sys.exit()
    K=json.load(open(f'/tmp/sh_{s}.json'));D=load(s);n=0
    for f in sys.argv[2:]:
        for l in open(f,encoding='utf-8'):
            if '|' not in l:continue
            i,t=l.rstrip('\n').split('|',1);k,c=K[int(i)];t=t.strip()
            t=c if t=='=' else t.replace('{T}','<br>'+''.join(re.findall(r'<table.*?</table>',c,re.S)));D[k]=t;n+=1   # '=' คงเคสเดิม (ไฟล์เขียนเรื่องยาวเอง) · {T} = ตารางเดิม
    os.makedirs(f'{R}/parts/station_short',exist_ok=True);json.dump(D,open(f'{R}/parts/station_short/{s}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    miss=[i for i,(k,_) in enumerate(K) if k not in D];print(s,'เขียน',n,'รวม',len(D),'/',len(K),'ยังไม่มี',miss)
