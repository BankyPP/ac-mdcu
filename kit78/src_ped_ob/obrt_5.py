import sys; sys.path.insert(0,'/tmp/shipw/kit78'); from rt import *; import rt,re; load('/tmp/all_ob_new.json')
B='MDCU78|RoB|';C='MDCU78|RoC|';D='MDCU78|RoD|';N='MDCU79|RoB|';Y='YUZU||'
ABN='RTCOG GY 64-020: การดูแลสตรีที่ผลการตรวจคัดกรองมะเร็งปากมดลูกผิดปกติ (2564)'
CIN='RTCOG GY 64-021: การดูแลรักษาสตรีที่เป็น CIN และ AIS (2564)'
IMM='RTCOG GY 66-029: การตรวจคัดกรองมะเร็งปากมดลูกในสตรีที่มีภูมิคุ้มกันต่ำ (2566)'
VD='RTCOG GY 65-024: การรักษาภาวะระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565)'
EC='RTCOG GY 67-036: การดูแลรักษามะเร็งเยื่อบุโพรงมดลูก (2567)'
CX='RTCOG GY 67-030: การคุมกำเนิดในสตรีที่มีโรคหรือภาวะทางการแพทย์ที่ซับซ้อน (2567)'
MHT='RTCOG GY 64-022: การรักษาด้วยฮอร์โมนในวัยหมดระดู (2564 · มีฉบับ GY 68-037 และ GY 69-040 แล้ว ยังไม่ได้เปิดอ่าน)'
IC9='RTCOG IC 009: การขูดมดลูกแบบแยกส่วน (เอกสารความรู้สำหรับผู้ป่วย)'
HIV='ACOG Committee Opinion No. 751: Labor and Delivery Management of Women With HIV Infection (2018)'
def G(k,*s):
  for x in reversed(s): g(k,x)
def cur(k,f): return (P.get(k) or {}).get(f,A[k][f])
def W(k,t):  # แทรกก่อนส่วนที่บอกว่าไฟล์/คีย์เขียนอะไร
  s=cur(k,'why'); m=list(re.finditer(r' · (?=(?:ตรงคีย์|คีย์|ไฟล์|ในไฟล์|ผู้จด))',s))
  if not m: raise SystemExit('หา tail ไม่เจอ '+k)
  i=m[-1].start(); r(k,'why',s[i:],' '+t+s[i:])
def add(k,i,t):
  s=cur(k,'summary')[i]; r(k,f'summary.{i}',s,s+' '+t)

# คัดกรองปากมดลูก · CIN · AIS
k=B+'46'; G(k,CIN); W(k,'RTCOG 2564 ให้รักษา CIN 2–3 ด้วย <b>ablation หรือ conization</b> เมื่อเห็นรอยโรคครบและ ECC ลบ'); add(k,6,'ตรงกับ RTCOG 2564')
k=D+'Cervical screening 1'; G(k,CIN,ABN); W(k,'RTCOG 2564 ก็ให้วินิจฉัย AIS ด้วย <b>excision เสมอ</b> ชิ้นเดียวลึก ≥10 mm และอายุ ≥35 ปีให้เก็บเยื่อบุโพรงมดลูกด้วย')
k=D+'Cervical screening 2'; G(k,ABN); W(k,'RTCOG 2564 ให้ <b>colposcopy + ECC</b> เช่นกัน และใช้เกณฑ์อายุ ≥35 ปีเดียวกัน'); add(k,3,'· RTCOG ต่างกัน: <b>cytology ทุก 6 เดือนจนครบ 2 ปี</b> หรือ co-test ที่ 6, 18, 30 เดือน')
k=N+'Gyn Cervical screening 1'; G(k,ABN); W(k,'RTCOG 2564 ให้ <b>colposcopy + ECC</b> หรือ see-and-treat ก็ได้ ยกเว้นอายุ &lt;25 ปี')
k=Y+'35.3'; G(k,CIN); W(k,'RTCOG 2564 รวม <b>CIN 2–3 ไว้กลุ่มเดียว</b>ว่ามีโอกาสพัฒนาเป็นมะเร็งสูง')
k=Y+'35.5'; G(k,ABN); W(k,'RTCOG 2564 ให้ cone เมื่อเป็น <b>AGC favor neoplasia หรือ AIS</b> ที่ตรวจไม่พบรอยโรค ส่วน AGC-NOS ที่ตรวจครบแล้วปกติให้ติดตาม')
add(k,4,'· RTCOG ต่างกัน: <b>cytology ทุก 6 เดือนจนครบ 2 ปี</b> หรือ co-test ที่ 6, 18, 30 เดือน'); r(k,'opinion','ตาม ASCCP 2019','ตาม ASCCP 2019 และ RTCOG 2564')
k=Y+'35.6'; G(k,ABN); W(k,'RTCOG 2564 ให้ <b>colposcopy + ECC</b> หรือพิจารณา see-and-treat ได้ ยกเว้นอายุ &lt;25 ปี')
add(k,4,'· RTCOG ต่างกัน: cone หรือ <b>co-test ที่ 6, 18, 30 เดือน</b>'); r(k,'opinion','และ ASCCP 2019 ','และทั้ง ASCCP 2019 กับ RTCOG 2564 ')
k=Y+'35.8'; G(k,ABN); W(k,'RTCOG 2564 ก็ให้ colposcopy ในหญิง ≥25 ปี และ<b>ไม่แนะนำตรวจ HPV ก่อน</b>'); add(k,6,'· RTCOG ให้เลือก HPV test หรือ cytology ที่ 6 และ 12 เดือนแทนได้')
k=Y+'35.11'; G(k,IMM); W(k,'RTCOG 2566 ให้อายุ 21–25 ปีตรวจ cytology <b>ทุก 1 ปี</b>เช่นกัน แต่ปกติต่อเนื่อง 3 ครั้งแล้วเป็น<b>ทุก 2 ปี</b> จึงต่างกับ CDC')
add(k,1,'· RTCOG ต่างกัน: อายุ 21–25 ปี ปกติ 3 ครั้ง → <b>ทุก 2 ปี</b>; อายุ &gt;25 ปี HPV หรือ co-test ลบ → ทุก 3 ปี')
r(k,'wrong.C',A[k]['wrong']['C'],'RTCOG 2566 ให้ห่างเป็น 2 ปีได้ในอายุ 21–25 ปีเมื่อ<b>ปกติต่อเนื่อง 3 ครั้ง</b> ลบแค่ 2 ครั้งจึงยังไม่ถึง ส่วน CDC ยืดเป็น 3 ปีเลย — จะถูกถ้าเป็นหญิง HIV 24 ปีที่ cytology รายปีปกติ<b>ครบ 3 ครั้ง</b> และใช้เกณฑ์ไทย')
r(k,'trap','ลบ 3 ครั้งรายปี = ทุก 3 ปี</b>','ลบ 3 ครั้งรายปี = ทุก 3 ปี</b> (RTCOG อายุ 21–25 ปี ทุก 2 ปี)')

k=Y+'35.12'; G(k,ABN,EC); W(k,'RTCOG 2564 ให้ AGC อายุ ≥35 ปีตรวจ <b>colposcopy + ECC + เก็บเยื่อบุโพรงมดลูก</b>'); add(k,3,'· RTCOG 2567 ก็ให้ endometrial sampling มาแทนการขูด')
k=Y+'35.14'; G(k,ABN); W(k,'RTCOG 2564 ให้เลือกได้ 3 ทาง คือ <b>reflex HPV</b>, colposcopy หรือ cytology ทุก 6 เดือน 2 ครั้ง')
add(k,2,'· RTCOG ต่างกัน: <b>cytology ที่ 6 และ 12 เดือน</b>')
r(k,'wrong.A','แต่ไวน้อยกว่าและช้ากว่า','(RTCOG ให้เลือกตรวจที่ 6 และ 12 เดือนได้) แต่ไวน้อยกว่าและช้ากว่า')
r(k,'wrong.C','<b>ตรวจเกินจำเป็น</b>','<b>ตรวจเกินจำเป็น</b> แม้ RTCOG จัดเป็นทางเลือกหนึ่ง')
r(k,'opinion','ตรง ASCCP 2019 ','ตรง ASCCP 2019 แต่ RTCOG 2564 ยอมรับ A และ C ด้วย ')
k=Y+'36.1'; G(k,ABN,CIN); W(k,'RTCOG 2564 ก็ให้ <b>cone เพื่อวินิจฉัย</b>เมื่อ HSIL แล้ว colposcopy เห็นไม่ครบ'); r(k,'opinion','ตรง ASCCP 2019 ที่','ตรง RTCOG 2564 และ ASCCP 2019 ที่')

# ชิ้นเนื้อเยื่อบุ · มะเร็งเยื่อบุ · หัตถการ
k=Y+'37.6'; G(k,EC); W(k,'RTCOG 2567 ก็ให้ sampling เป็น<b>หัตถการแรกแทนการขูดมดลูก</b>'); r(k,'opinion','— ACOG 2018','— RTCOG 2567, ACOG 2018')
k=C+'Gyn Endometrium 2'; G(k,IC9); W(k,'RTCOG IC 009 เรียงแบบเดียวกัน คือ<b>ขูดคลองปากมดลูกก่อน</b> แล้วจึงวัดความลึกและขูดโพรง'); add(k,4,'· RTCOG IC 009 ให้ทะลุราว <b>0.3–0.9%</b>')
k=Y+'37.8'; G(k,'ACOG Committee Opinion No. 800: The Use of Hysteroscopy for the Diagnosis and Treatment of Intrauterine Pathology (2020)'); W(k,'ACOG CO 800 ให้ดูตำแหน่ง สาเหตุ และความรุนแรง และผ่าตัดทันทีเมื่อ<b>เลือดออกมาก สงสัยอวัยวะบาดเจ็บ หรือทะลุจากไฟฟ้า</b>')
k=D+'Endometrial cancer 4'; G(k,EC); W(k,'RTCOG 2567 จัดเป็น low risk และ<b>ไม่ให้การรักษาเพิ่มเติม</b>เช่นกัน')
k=Y+'35.2'; G(k,'ACOG Clinical Consensus: Pain Management for In-Office Uterine and Cervical Procedures (2025)'); W(k,'แต่ ACOG 2025 ต่างกัน คือ <b>lidocaine แบบพ่นหรือฉีด</b>อาจลดปวดตอนตัดชิ้นเนื้อได้แต่ใช้เวลานานขึ้น'); add(k,1,'แต่ ACOG 2025 ว่าใช้วิธีเบี่ยงเบนความสนใจอย่างเดียวไม่พอ')

# ฮอร์โมน · STI · HIV · ประจำเดือนขาด
k=Y+'ปก.8'; G(k,MHT); W(k,'RTCOG 2564 ให้เติม<b>ทุกรายที่มีมดลูก</b>ด้วยเหตุผลเดียวกัน'); add(k,1,'· RTCOG แบบเป็นรอบให้ <b>≥10–14 วัน/เดือน</b>')
k=D+'Sexual assault 1'; G(k,VD); W(k,'RTCOG 2565 ใช้ <b>500 mg IM ครั้งเดียว</b>เป็นยาแรกรักษาหนองใน แต่ไม่ได้กล่าวถึงการป้องกันหลังถูกล่วงละเมิด')
k=Y+'29.13'; G(k,CX); W(k,'RTCOG 2567 ระบุว่า<b>ถุงยางป้องกันการส่งต่อเชื้อ</b>ในคู่ผลเลือดต่างได้ แต่ไม่ได้กล่าวถึง sperm washing')
k=C+'Infection 1'; G(k,HIV); W(k,'ACOG CO 751 ก็ให้ <b>ART ระหว่างตั้งครรภ์</b>ตามแนวทางผู้ใหญ่')
k=N+'Infection 6'; G(k,HIV); W(k,'ACOG CO 751 ก็ให้ ART ระหว่างตั้งครรภ์ และ<b>คลอดทางช่องคลอดได้เมื่อ VL ≤1,000</b>')
k=Y+'11.1'; G(k,HIV); W(k,'ACOG CO 751 ต่างกัน คือให้ <b>IV zidovudine</b> เมื่อ viral load สูงหรือไม่ทราบค่าใกล้คลอด')
k=C+'Gyn Amenorrhea 3'; G(k,'ACOG Committee Opinion No. 702: Female Athlete Triad (2017)'); add(k,5,'ตรงกับ ACOG CO 702')
k=C+'Gyn Amenorrhea 4'; G(k,'ACOG Committee Opinion No. 740: Gynecologic Care for Adolescents and Young Women With Eating Disorders (2018)'); add(k,6,'· ACOG CO 740 ไม่ให้ใช้ COC เพียงเพื่อแก้ประจำเดือนขาด')
save('data_obgyn','zqZ_05')
