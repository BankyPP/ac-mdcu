import sys,os
sys.path.insert(0,os.path.abspath(os.path.dirname(__file__)+'/..'))
from hylib import groups,out
GR=groups("PID")
esc=lambda s:s.replace(' >',' &gt;').replace(' <2',' &lt;2').replace(' <1',' &lt;1')
def G(*n):return [k for i in n for k in GR[i]]
R=lambda m:len({k.rsplit('|',1)[0] for k in m})
def S(id,title,trend,asked,pattern,pearls,*n):
    d=dict(id=id,title=title,trend=trend,asked=[esc(x) for x in asked],pattern=[esc(x) for x in pattern],pearls=[esc(x) for x in pearls],members=G(*n))
    if not trend:del d['trend']
    return d
def GP(title,*s):return dict(title=title,sections=sorted(s,key=lambda x:-R(x['members'])))
g=[
GP("วินิจฉัย PID",
S("clinical-criteria","เกณฑ์ทางคลินิก (CDC): minimum vs additional","จุดตัดสินว่าเริ่มยาได้หรือยัง",
["วิธีที่เหมาะสุดสำหรับ initial clinical diagnosis และตัดสินใจเริ่มยา → pelvic examination","minimum criteria ข้อใด → cervical motion tenderness","ข้อใด NOT additional criterion → pelvic pain","ไข้ ปวดท้องน้อยมาก อาเจียน uterine + right adnexal tenderness + CMT → Dx","ตกขาว + CMT + jerky motile organism + WBC มาก → trichomoniasis with PID"],
["จุดตั้งต้น: หญิงเสี่ยง STI + <b>ปวดท้องน้อย / เชิงกราน</b> โดยไม่พบเหตุอื่น","<b>Minimum ≥1 ใน 3</b>: cervical motion tenderness · uterine tenderness · adnexal tenderness → <b>เริ่ม empirical antibiotic ได้เลย</b>","<b>Additional</b> (เพิ่มความจำเพาะ): ไข้ทางปาก >38.3 °C · mucopurulent discharge / cervical friability · WBC มากใน saline microscopy · ESR สูง · CRP สูง · พบ GC / CT","<b>Most specific</b>: endometrial biopsy พบ endometritis · TVS / MRI ท่อหนามีน้ำหรือ TOA · laparoscopy","ผลเชื้อจากปากมดลูกลบไม่ตัด PID","ถ้ามี vaginitis / cervicitis ต้อง bimanual ทุกครั้งเพื่อหา CMT"],
["ไข้, WBC, CRP เป็น additional ไม่ใช่ minimum","เจ็บข้างขวา + ไข้ + อาเจียนล่อให้ตอบ appendicitis — uterine tenderness + CMT ชี้ PID","เห็น Trichomonas แล้วอย่าหยุด ช่องคลอดอักเสบอย่างเดียวไม่ทำให้มี CMT"],19,26,33,15,11),
S("laparoscopy-hsg","Most accurate = laparoscopy · ห้ามใช้ HSG","",
["most accurate method to diagnose PID → diagnostic laparoscopy","investigation ใดไม่ใช้วินิจฉัย PID → hysterosalpingography"],
["<b>Laparoscopy</b>: เห็นท่อบวมแดง มีหนอง เก็บเชื้อ แยก appendicitis / torsion ได้ แต่รุกรานและไม่เห็น endometritis → ใช้เมื่อไม่แน่ใจหรือไม่ตอบสนองต่อยา","<b>TVS</b> = ภาพแรก หา TOA และตัดโรคอื่น","Endometrial biopsy, culdocentesis (ได้หนอง) = เคยใช้ / ช่วยสนับสนุนได้","<b>HSG ห้ามทำขณะติดเชื้อ</b> เพราะดันเชื้อขึ้นท่อและช่องท้อง ใช้ตรวจท่อหลังหาย"],
["<b>most accurate / definitive</b> → laparoscopy · <b>initial / ตัดสินใจเริ่มยา</b> → pelvic exam (SI134)","SI128 รุ่นพี่เลือก culdocentesis แต่คลังตอบ HSG เพราะเป็นข้อห้าม ไม่ใช่แค่เลิกนิยม"],3,7),
S("hcg-first","CMT + ตกขาว: next step = pregnancy test","",
["CMT + vaginal discharge → ทำอะไรต่อ (ตัวลวง empirical antibiotic, laparoscopy, ESR / CRP, Fowler’s position)"],
["<b>hCG ก่อนเสมอ</b>ในวัยเจริญพันธุ์ที่ปวดท้องน้อย เพราะ ectopic ก็มี CMT","hCG <b>ลบ</b> + minimum criteria → empirical antibiotic ทันที","hCG <b>บวก</b> → TVS หา ectopic; ถ้าเป็น PID จริงต้อง admit IV และเลี่ยง doxycycline"],
["โจทย์บอกแล้วว่าไม่ท้อง หรือไม่มีช้อย hCG → ตอบ empirical antibiotics"],13),
S("acute-chronic-pain","PID กับ acute / chronic pelvic pain","",
["สาเหตุทางนรีเวชที่พบบ่อยสุดของ acute pelvic pain → PID","ข้อความใด FALSE เรื่อง chronic pelvic pain → PID is the most common cause"],
["<b>Acute</b>: PID, ถุงน้ำรังไข่แตก, torsion, myoma เสื่อม; ตัด ectopic ก่อน","<b>Chronic (≥6 เดือน)</b>: นรีเวชนำด้วย <b>endometriosis</b> รองมา adhesion, adenomyosis; นอกนรีเวช = IBS, bladder pain syndrome, myofascial","PID เป็นสาเหตุหนึ่งของ CPP แต่ไม่ใช่อันดับหนึ่ง","CPP ดูแลแบบ multidisciplinary"],
["ขีดคำว่า acute หรือ chronic ก่อน แล้วค่อยเลือก PID หรือ endometriosis"],10,18),
S("hiv-abdominal-mass","HIV + ก้อนในท้องโตหลายเดือน → imaging ก่อน","",
["HIV กิน HAART 3 เดือน ปวดท้องเรื้อรัง ก้อนโตเหมือนท้อง → next step → CT / MRI"],
["โตช้าหลายเดือน <b>ไม่มีไข้ ไม่มี CMT</b> → ต้องรู้ที่มาก่อน: hCG + ultrasound → CT / MRI แล้วจึง biopsy / รักษา","DDx: lymphoma, TB ช่องท้อง (รวม IRIS หลังเริ่ม ART), ก้อนรังไข่, myoma, abscess","ปวดเฉียบพลัน + ไข้ + CMT + adnexal mass → TOA → IV antibiotic"],
["รุ่นพี่ SI133 วง IV antibiotic เพราะคิดถึง TOA — ถ้าโจทย์จริงมีไข้ คำตอบเปลี่ยนได้"],16)),
GP("เชื้อก่อโรค กลไก และปัจจัยเสี่ยง",
S("pathogenesis","กลไก: ascending infection และ cervical mucus barrier","คำตอบซ้ำเดิมหลายปี",
["ปัจจัยใด NOT part of pathogenesis ของ PID → previous tubal surgery","เสีย barrier ใดเชื้อจึงขึ้นได้ → endocervical mucus barrier","ข้อความใดถูก → ส่วนใหญ่เกิดจาก ascending infection"],
["ลำดับ: cervicitis → endometritis → salpingitis → peritonitis / TOA","<b>Cervical mucus</b> ข้น + IgA, lysozyme = ด่านหลัก เสียเมื่อ GC / CT, BV (เอนไซม์ย่อยมูก), <b>มีระดู</b>, หัตถการผ่าน cervix","เริ่มด้วย GC / CT แล้ว <b>anaerobe</b>, gram-negative ตามขึ้น = polymicrobial","เพศสัมพันธ์และระดูอยู่ในกลไก; <b>tubal surgery ไม่ใช่</b> (tubal ligation กลับกันเชื้อ)","ส่วนใหญ่ mild–moderate รักษา OPD ได้"],
["ช้อยเขียน ‘<b>disruption</b> of mucus barrier’ = กำแพงเสีย เป็นกลไกจริง อย่าเผลอเลือก","ciliary beat เสียเป็น<b>ผล</b>ของ PID ไม่ใช่ด่านแรก","all patients ต้อง admit / ผ่าตัด = ผิด"],2,31,32),
S("chlamydia-silent","Silent PID → Chlamydia trachomatis","",
["เชื้อที่ติดแบบไม่มีอาการแล้วทำให้ tubal infertility บ่อยสุด","most common organism of silent PID"],
["<b>Silent = Chlamydia</b>: obligate intracellular ใน columnar epithelium หญิง 70–80% ไม่มีอาการ","ภูมิต่อ chlamydial <b>HSP60</b> → cilia เสีย พังผืด ท่อตัน → infertility, ectopic แม้ไม่เคยปวด","<b>GC</b> = เฉียบพลัน หนอง ไข้สูง","คัดกรอง GC / CT ปีละครั้งในหญิงมีเพศสัมพันธ์อายุ <25 ปี (CDC)"],
["คำว่า PID ชวนให้ตอบ N. gonorrhoeae — ดูคำว่า silent / asymptomatic"],4,5),
S("gc-complication","Gonorrhea → salpingitis / PID","",
["complication ของ gonorrhea → PID","complication ของ N. gonorrhoeae → salpingitis","พบ intracellular gram-negative diplococci → complication"],
["<b>Gram-negative intracellular diplococci = N. gonorrhoeae</b>","ขึ้นไปท่อนำไข่ → <b>salpingitis / PID</b> → TOA, tubal infertility, ectopic, chronic pelvic pain, Fitz-Hugh–Curtis","อื่น ๆ: Bartholin abscess, disseminated gonococcal infection","ป้องกัน: ceftriaxone 500 mg IM + doxycycline 100 mg bid 7 วัน (ถ้ายังไม่ตัด CT) + รักษาคู่นอน"],
["Chlamydia = co-infection ไม่ใช่ complication","Bartholin cyst <b>carcinoma</b> เป็นตัวล่อ"],9,14,24),
S("risk-factors","ปัจจัยเสี่ยงของ PID","",
["ข้อใด NOT a risk factor ของ acute PID → oral contraceptive pill"],
["<b>เสี่ยง</b>: อายุ <25 ปี · คู่นอนหลายคน / คนใหม่ · เคยเป็น PID · คู่นอนมี STI · IUD เฉพาะ <b>3 สัปดาห์แรกหลังใส่</b> · douching / BV","<b>COC</b>: progestin ทำมูกข้น ระดูน้อย → symptomatic PID น้อยหรือเบาลง","COC ไม่ป้องกันการติด GC / CT ยังต้องใช้ถุงยาง"],
["IUD หลังพ้น 3 สัปดาห์ไม่เพิ่มความเสี่ยงชัดเจน"],34)),
GP("รักษา PID และคู่นอน",
S("regimen-empirical","Empirical antibiotics: regimen และเริ่มเมื่อใด","",
["รพ.ห่างไกล regimen ใดเหมาะ → ceftriaxone + doxycycline (with metronidazole)","CMT + uterine tenderness + 39 °C → empirical antibiotics (ตัวลวง รอผลเชื้อ, D&C)","stage I (salpingitis ไม่มี peritonitis) → เริ่มยาแบบ outpatient"],
["<b>OPD (CDC 2021)</b>: ceftriaxone <b>500 mg IM</b> ครั้งเดียว (≥150 kg ให้ 1 g) + doxycycline <b>100 mg bid 14 วัน</b> + metronidazole <b>500 mg bid 14 วัน</b>","หน้าที่ยา: ceftriaxone → GC / gram-negative · doxycycline → CT · metronidazole → anaerobe / BV","<b>เริ่มทันที ไม่รอผลเชื้อ</b> เก็บ NAAT, ตรวจ HIV / syphilis แล้วให้ยาเลย","นัดประเมินใน <b>72 ชม.</b> ไม่ดีขึ้น → admit ทบทวน Dx หา TOA","mild–moderate: OPD ได้ผลเท่ายาฉีดทั้งการหายและการตั้งครรภ์ภายหลัง","ใส่ IUD อยู่ไม่ต้องถอดทันที ประเมินที่ 48–72 ชม."],
["SI127 รุ่นพี่จำคำตอบเป็น ceftriaxone + azithromycin (สูตร cervicitis เก่า) — ยึด <b>doxycycline</b> เมื่อมีให้เลือก","ยาเดี่ยว (metronidazole, clindamycin, doxycycline) คลุมไม่ครบ","ไข้ 39 °C ถามว่าทำอะไร = ให้ยา ส่วนที่ให้ยา = admit IV"],8,21,28),
S("admit-iv","เมื่อไรต้อง admit ให้ IV: stage II, rebound","",
["20 ปี ปวดท้องน้อย 1 สัปดาห์ ไข้ต่ำ <b>rebound</b> + CMT → admit IV antibiotics","stage II (salpingitis + pelvic peritonitis) → admit IV"],
["<b>Gainesville stage</b>: I salpingitis ไม่มี peritonitis → OPD · II มี peritonitis → IV · III TOA / ท่ออุดตัน → IV ± ระบายหนอง · IV ruptured TOA → ผ่าตัด","<b>Admit (CDC 2021)</b>: ตัดภาวะผ่าตัดไม่ได้ (appendicitis), TOA, ตั้งครรภ์, อาการรุนแรง / อาเจียน / ไข้สูง >38.5 °C, กินยาไม่ได้หรือไม่ตอบสนองต่อยากิน","<b>IV</b>: ceftriaxone 1 g q24h + doxycycline 100 mg q12h + metronidazole 500 mg q12h · หรือ cefoxitin 2 g q6h + doxycycline","ทางเลือก: clindamycin 900 mg q8h + gentamicin","ดีขึ้น 24–48 ชม. → เปลี่ยนยากินจนครบ 14 วัน"],
["ไข้ต่ำไม่ได้แปลว่า mild — ดูหน้าท้องก่อน","Pelvic peritonitis ใน PID = ยาฉีด ไม่ใช่ laparotomy ทันที"],27,29),
S("partner","คู่นอนไม่มีอาการ / ไม่ยอมรักษา","",
["คู่นอนปฏิเสธเพราะไม่มีอาการ → urethral swab และรักษา","รักษาครบแล้วแต่สามีไม่ยอมกินยา → แนะนำใช้ถุงยาง 100%"],
["ตรวจและรักษา <b>คู่นอนใน 60 วัน</b>แบบ presumptive คลุม GC + CT <b>ไม่ว่าผลเชื้อหญิงเป็นอะไร</b>","ชายที่ติด CT / GC มักไม่มีอาการ → ใช้ผล swab / first-void urine NAAT ช่วยคุย","งดเพศสัมพันธ์จนรักษาครบทั้งคู่; ยังปฏิเสธ → <b>ถุงยางทุกครั้ง</b> + เสนอ EPT","PID ซ้ำแต่ละครั้งเพิ่ม infertility, ectopic, chronic pain"],
["มีช้อยตรวจ / รักษาคู่ → เลือกก่อน; ไม่มี → ถุงยาง","ใบปฏิเสธการรักษา, ให้ antibiotic ป้องกันรายเดือน, หาเชื้อซ้ำในหญิง = ไม่แก้ปัญหา","CDC 2021 เข้มกว่าคีย์: ให้งดเพศสัมพันธ์ ถุงยางเป็นทางรอง"],12,17),
S("pid-pregnancy","สงสัย PID ในหญิงตั้งครรภ์ → admit IV","",
["LMP 6 สัปดาห์ UPT บวก เลือดออก CMT + right adnexal tenderness สงสัย PID → IV antibiotics"],
["<b>ตั้งครรภ์ + PID = admit IV ทุกราย</b> (CDC 2021) เสี่ยงแท้ง คลอดก่อนกำหนด","<b>เลี่ยง doxycycline</b> ใช้ azithromycin คลุม CT แทน ปรึกษาผู้เชี่ยวชาญ","ต้องตัด <b>ectopic</b> ด้วย TVS + β-hCG ก่อนหรือพร้อมกัน"],
["ภาพนี้จริง ๆ ชวนคิด ectopic มากกว่า — ถ้ามีช้อย TVS / β-hCG ให้เลือกก่อน; ไม่มีจึงตอบ IV antibiotics","ช้อย progesterone กันแท้งเป็นตัวล่อ"],20),
S("ruptured-toa","Ruptured TOA → exploratory laparotomy","",
["TOA ได้ gentamicin + clindamycin อยู่ เกิด generalized peritonitis + tachycardia → ทำอะไร"],
["<b>ท้องแข็งทั่ว + tachycardia / shock = ฝีแตก</b> → resuscitate + broad-spectrum IV + <b>ผ่าตัดด่วน</b> ดูดหนอง ตัดส่วนที่เสีย ล้างช่องท้อง วาง drain","TOA <b>ไม่แตก</b>: admit IV อย่างน้อย 24 ชม.; ไม่ดีขึ้นใน 48–72 ชม. หรือฝีใหญ่ → image-guided drainage / ผ่าตัด","ยากินต่อหลัง TOA ต้องคลุม anaerobe (doxycycline + metronidazole หรือ clindamycin) รวม ≥14 วัน","ไม่จำเป็นต้อง TAH + BSO ทุกราย ขึ้นกับการลุกลามและความต้องการมีบุตร"],
["CT-guided drainage / เปลี่ยนยา = สำหรับฝีที่ยังไม่แตก"],30),
S("contraception","คุมกำเนิดขณะเป็น PID: implant + condom","",
["เป็น PID อยากคุม 3 ปี ระดูมา 7 วันก่อน → implant + condom (ตัวลวง IUD + condom)"],
["<b>ใส่ IUD ใหม่ขณะเป็น PID = MEC 4</b>","Implant = MEC 1 คุมได้ 3 ปี ล้มเหลวราว 0.1% ต่อปี","เริ่มหลังวันที่ 5 ของรอบ → มั่นใจว่าไม่ท้อง + <b>ถุงยาง backup 7 วัน</b> และใช้ต่อเพื่อกัน STI","ผู้ที่ใส่ IUD อยู่แล้วและเป็น PID (MEC 2) ไม่ต้องถอดทันที"],
["เลข ‘7 วัน’ ในโจทย์มีไว้ให้นึกถึง backup"],23)),
GP("ภาวะแทรกซ้อนของ PID",
S("fitz-hugh-curtis","Fitz-Hugh–Curtis syndrome","คำถามเดิมวนแทบทุกปี",
["35 ปี RUQ pain เคยเป็น gonococcal PID 8 เดือนก่อน → Dx","recurrent PID จาก N. gonorrhoeae + RUQ pain → Dx (ตัวลวง cholecystitis, hepatitis, TOA, ureteric stone)"],
["<b>RUQ pain + ประวัติ PID = perihepatitis</b> (GC หรือ CT) ลามตาม right paracolic gutter ไปที่ <b>Glisson capsule</b> ไม่ลงเนื้อตับ","ปวดแบบ pleuritic ร้าวไหล่ขวา · <b>LFT ปกติหรือสูงเล็กน้อย</b> · US ถุงน้ำดีปกติ","ระยะเรื้อรัง: <b>violin-string adhesion</b> ระหว่างตับกับผนังหน้าท้อง เห็นจาก laparoscopy","รักษาด้วยสูตร PID; เลาะพังผืดเมื่อปวดเรื้อรัง"],
["‘pelvic adhesion’ และ TOA อธิบายปวดท้องน้อย ไม่ใช่ RUQ","เกิดหลัง PID เป็นเดือนได้ (พังผืดเรื้อรัง)"],1,6,25),
S("tubal-infertility","PID ซ้ำ → tubal factor infertility","",
["ไม่เคยตั้งครรภ์ เคยเป็น PID 2 ครั้ง → ปัญหาอยู่ที่ใด → tubal factor"],
["PID ทำลาย cilia ท่อตัน / hydrosalpinx → <b>tubal factor</b>","ความเสี่ยง infertility ราว <b>10% หลังครั้งแรก, 20% หลังสองครั้ง, >40% หลังสามครั้งขึ้นไป</b>","เพิ่ม ectopic pregnancy และ chronic pelvic pain","ตรวจท่อด้วย HSG เมื่อหายจากการติดเชื้อแล้ว หรือ laparoscopy + chromotubation"],
["ชื่อ pelvic inflammatory disease ล่อให้ตอบ pelvic factor"],22))]
g.sort(key=lambda x:-R([k for s in x['sections'] for k in s['members']]))
for x in g:print(R([k for s in x['sections'] for k in s['members']]),x['title'],[(s['id'],R(s['members']),len(s['members'])) for s in x['sections']])
used={k for x in g for s in x['sections'] for k in s['members']}
print('missing groups',[i for i,ks in GR.items() if not set(ks)<=used])
out('pid',dict(tag="PID",title="Pelvic inflammatory disease (PID)",intro="<ul><li>ออกเกือบทุก rotation ด้วยเรื่องชุดเดิม: <b>Fitz-Hugh–Curtis</b>, <b>กลไก ascending infection</b>, <b>Chlamydia = silent PID</b>, <b>เกณฑ์วินิจฉัย</b> และ <b>การรักษา / คู่นอน</b></li><li>ลำดับคิดในเคส: <b>hCG ก่อน → bimanual หา CMT / uterine / adnexal tenderness → เริ่มยาทันที → ตัดสินว่า OPD หรือ admit</b></li><li>คำในโจทย์เป็นตัวตัดสิน: most accurate = laparoscopy, initial = pelvic exam, silent = Chlamydia, rebound = admit IV, ท้องแข็งทั่ว + HR เร็ว = TOA แตก → ผ่าตัด</li><li>ยา OPD ตาม CDC 2021: ceftriaxone 500 mg IM ครั้งเดียว + doxycycline 100 mg bid + metronidazole 500 mg bid 14 วัน</li></ul>",groups=g))
