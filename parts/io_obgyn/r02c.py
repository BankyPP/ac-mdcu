from lib import *
F="R02 — ไฟล์ดำ MEQ: A = MEQs Case by PG/EXE (33 หน้า) · B = Key ไฟล์ดำ 2024 (36 หน้า) รวมเป็นชุดเดียว"
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','r02'))
from cases import CASES
ALIAS={'12 (Part 4)':('12',3),'11 และ 28':('28',0)}
def pt(n,i): return f'<p class="stem"><b>Part {i}:</b> {CASES[str(n)][3][i-1][0]}</p>'
def cs(n,ttl,ref,*b):
    k,i=ALIAS.get(str(n),(str(n),0)); stem=CASES[k][3][i][0]
    if str(n) not in ALIAS: ref=f'A p{CASES[k][1]} · B p{CASES[k][2]}'
    return _cs(n,ttl,ref,stem,*b)
def _cs(n,ttl,ref,stem,*b): return box(f'เคส {n} · {ttl}',ref,f'<p class="stem"><b>โจทย์:</b> {stem}</p>'+''.join(b))
def q(t,*a): return f'<p><b>❓ {t}</b></p>'+''.join(a)
G={'pt':"RTCOG Clinical Practice Guideline OB 67-035: Preterm labor and PPROM (พ.ศ. 2567)",
'ht':"RTCOG Clinical Practice Guideline OB 63-021: ภาวะความดันโลหิตสูงในสตรีตั้งครรภ์ (พ.ศ. 2563 · มีฉบับใหม่ OB 69-046 ที่ยังไม่ได้อ่าน)",
'ind':"RTCOG Clinical Practice Guideline OB 65-028: การชักนำการคลอด (พ.ศ. 2565)",
'anc':"RTCOG Clinical Practice Guideline OB 66-029: การฝากครรภ์ (พ.ศ. 2566)",
'ab':"RTCOG Clinical Practice Guideline OB 66-031: การยุติการตั้งครรภ์ (พ.ศ. 2566)",
'pas':"RTCOG Clinical Practice Guideline OB 67-037: Placenta accreta spectrum (พ.ศ. 2567)",
'aub':"RTCOG Clinical Practice Guideline GY 65-025: Abnormal uterine bleeding (พ.ศ. 2565)",
'em':"RTCOG Clinical Practice Guideline GY 67-036: Endometrial cancer (พ.ศ. 2567)",
'cin':"RTCOG Clinical Practice Guideline GY 64-021: CIN และ AIS (พ.ศ. 2564)",
'inf':"RTCOG Clinical Practice Guideline GY 65-023: ภาวะมีบุตรยาก (พ.ศ. 2565)",
'pph':"RTCOG Clinical Practice Guideline OB 63-020: Postpartum hemorrhage (พ.ศ. 2563)",
'ane':"RTCOG Clinical Practice Guideline OB 68-039: ภาวะโลหิตจางในสตรีตั้งครรภ์ (พ.ศ. 2568)",
'sd':"RTCOG Clinical Practice Guideline OB 63-023: การคลอดไหล่ยาก (พ.ศ. 2563)",
'sti':"CDC. Sexually Transmitted Infections Treatment Guidelines, 2021",
'figo18':"FIGO staging of carcinoma of the cervix uteri (2018)",
'law':"พ.ร.บ.แก้ไขเพิ่มเติมประมวลกฎหมายอาญา (ฉบับที่ 28) พ.ศ. 2564 มาตรา 301 และ 305",
'sur':"พ.ร.บ.คุ้มครองเด็กที่เกิดโดยอาศัยเทคโนโลยีช่วยการเจริญพันธุ์ทางการแพทย์ พ.ศ. 2558",
'gtd':"FIGO. Diagnosis and management of gestational trophoblastic disease: 2025 update",
'nvp':"ACOG Practice Bulletin 189: Nausea and Vomiting of Pregnancy (2018)",
'ect':"ACOG Practice Bulletin 193: Tubal Ectopic Pregnancy (2018)",
'tor':"ACOG Committee Opinion 783: Adnexal Torsion in Adolescents (2019)",
'hd':"ACOG Practice Bulletin 212: Pregnancy and Heart Disease (2019)",
'ssc':"Surviving Sepsis Campaign Guidelines 2021"}
