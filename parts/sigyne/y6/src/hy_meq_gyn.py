# สร้าง si/data_obgyn/sum_meq_case_gyn.js และ sum_meq_seq_gyn.js
import sys,re,os
os.chdir(os.path.abspath(os.path.dirname(__file__)+"/../../../.."));sys.path.insert(0,"parts/sigyne/y6")
from hylib import out
def K(ro,part,*n): return [f"{ro.replace(' ','|')}|{part}#{i}" for i in n]
def C(ro,*n): return K(ro,"MEQ",*n)
def S(id,title,members,trend,asked,pattern,kw,pearls,flow=None,ddx=None):
    d=dict(id=id,title=title,trend=trend,asked=asked)
    if flow: d["flow"]=flow
    d.update(pattern=pattern,kw=kw)
    if ddx: d["ddx"]=ddx
    d.update(pearls=pearls,members=members);return d
rot=lambda ks:len({"|".join(k.split("|")[:2]) for k in ks})
def fin(gs):
    for g in gs: g["sections"].sort(key=lambda s:-rot(s["members"]))
    gs.sort(key=lambda g:-rot([k for s in g["sections"] for k in s["members"]]));return gs
def esc(o):
    if isinstance(o,str): return re.sub(r"<(?=[\s\d=≥≤])","&lt;",o)
    if isinstance(o,list): return [esc(x) for x in o]
    return {k:(v if k=="members" else esc(v)) for k,v in o.items()} if isinstance(o,dict) else o

aub=[
S("aub-pcos-workup","AUB อายุ 45 ปี: PCOS / anovulation กับโรคเยื่อบุ",C("SI133 Ro403",1,2,3)+C("SI134 Ro403",1,2,3),"เคสเดียวกัน (หญิง 45 ปีทำงานร้านอาหารในอเมริกา) ออกซ้ำสองปี",
["ซักประวัติเพิ่ม (เวลา 12 นาทีใน SI134)","ให้ DDx 2 โรค","ส่งตรวจเพิ่ม (SI134 จำกัด 2 อย่าง)"],
["<b>ประวัติ</b>: ปริมาณ / ลิ่มเลือด / หลังมีเพศสัมพันธ์ → หน้ามืด ใจสั่น → LMP และรอบเดิม → เพศสัมพันธ์ คุมกำเนิด ความต้องการบุตร → ปวดระดู ก้อน ตกขาว → ฮอร์โมน tamoxifen anticoagulant สมุนไพร → thyroid น้ำนมไหล สิว ขนดก → จ้ำเลือดง่าย → อ้วน DM ครอบครัว (Lynch) → Pap / HPV ล่าสุด","ใช้กรอบ <b>PALM-COEIN</b> ไล่ให้ครบ และขึ้นต้นด้วยความรุนแรงกับการตั้งครรภ์","<b>DDx</b>: (1) <b>PCOS → AUB-O</b> (ระดูไม่สม่ำเสมอ ขนดก สิว หน้ามัน) (2) <b>Endometrial hyperplasia / EIN หรือ carcinoma → AUB-M</b> (unopposed estrogen)","<b>Investigation</b>: UPT + CBC → <b>TVS</b> → <b>endometrial sampling</b> (Pipelle / fractional curettage) ± hysteroscopy → TSH, prolactin, testosterone, DHEAS, 17-OHP → OGTT / HbA1c, lipid","เลือกได้แค่ 2 อย่าง = <b>TVS + endometrial sampling</b>","RTCOG GY 65-025: sampling ทุกราย &gt;45 ปีที่มี AUB และ &lt;45 ปีที่เสี่ยง (อ้วน, PCOS, anovulation เรื้อรัง, tamoxifen, รักษาไม่ดีขึ้น)"],
["AUB-O จาก PCOS / chronic anovulation","Endometrial hyperplasia / EIN / carcinoma","unopposed estrogen","UPT","CBC","TVS","endometrial sampling / fractional curettage"],
["คีย์ลายมือตอบ PCOS คู่กับ CAH — อธิบาย androgen ได้แต่พลาดโรคที่ต้องตัดออก ให้ใช้คู่ PCOS + EIN / carcinoma","ก่อนหมดระดู ความหนาเยื่อบุใน TVS ใช้ตัดมะเร็งไม่ได้","ส่งแต่ฮอร์โมนโดยไม่ตรวจเยื่อบุ = ไม่ได้คะแนน","ทำหมันแล้วก็ยังต้อง UPT"],
["Part 1: หญิง 45 ปี เลือดออก 2 สัปดาห์–2 เดือน → ซักประวัติ","Part 2: ให้สิว ขนดก อ้วน / ระดูไม่สม่ำเสมอ มดลูก 7×5×4 cm → DDx 2 โรค + investigation","Part 3: ขูดมดลูกแล้ว sound ลึกขึ้น → uterine perforation","Part 4 (SI134): สงสัย EIN → เลือกการรักษา"],
["Endometrial polyp","Nonclassic CAH","Androgen-secreting tumor (มาเร็ว เสียงห้าว clitoromegaly)","Thyroid disease","Cushing syndrome"]),
S("uterine-perforation","Uterine perforation จากการขูดมดลูก",C("SI133 Ro403",5)+C("SI133 Ro407",3,4)+C("SI134 Ro403",4,5),"เป็นจุดหักมุมของเคส AUB ทั้งสามรอบ",
["Uterine sound วัดสองครั้ง ครั้งหลังลึกกว่า เรียกว่าอะไร","Sound 7 cm ก่อนขูด 15 cm หลังขูด เกิดอะไรขึ้น","Loss of resistance ใส่เครื่องมือได้ลึกเรื่อย ๆ สงสัยอะไร","Initial management"],
["<b>Dx</b>: uterine perforation — โพรงมดลูกปกติลึกราว 6–9 cm และเปลี่ยนไม่ได้ในครั้งเดียวกัน","<b>1) หยุดหัตถการทันที</b> ไม่ใส่ sound / curette / suction ซ้ำ","<b>2)</b> V/S, หน้าท้อง, เลือดออก → NPO, IV, CBC, G/M แจ้งแพทย์อาวุโส","<b>3)</b> Ultrasound หา free fluid / hemoperitoneum","<b>4) Stable + เครื่องมือทื่อ + fundus แนวกลาง</b> → observe V/S และ abdominal sign หลายชั่วโมง ± antibiotic","<b>5) Suction / ของมีคม, ทะลุด้านข้าง, เห็นไขมันหรือลำไส้</b> → diagnostic <b>laparoscopy แม้ stable</b>","<b>6) Unstable / peritonitis / เลือดออกมาก</b> → resuscitate + emergency laparotomy (หรือ laparoscopy)","ส่งชิ้นเนื้อตรวจ แจ้งผู้ป่วยตามจริง สอนอาการกลับมา (ปวดมากขึ้น ไข้ อาเจียน หน้ามืด) และเก็บชิ้นเนื้อใหม่ภายหลังใต้ US / hysteroscopy"],
["uterine perforation","loss of resistance","stop procedure immediately","monitor vital signs + abdominal signs","ultrasound for free fluid","laparoscopy / exploratory laparotomy if unstable"],
["คีย์สองฉบับของ SI134 ต่างกัน: ฉบับหนึ่ง observe ก่อน อีกฉบับ laparoscopy แม้ stable — เคสนั้นใช้ curette มีคมและได้เนื้อขาวที่อาจเป็น omentum จึงเอนไปทางส่องกล้อง ให้เขียนทั้งสองเงื่อนไข","US ปกติไม่ตัด bowel injury ซึ่งแสดงช้าได้หลายวัน","ห้ามหยั่งซ้ำเพื่อยืนยัน · ห้ามตอบว่ามดลูกโตขึ้น"],
["กำลังขูดมดลูกหาสาเหตุ AUB → ให้ความลึก sound สองค่าหรือ loss of resistance","ถามชื่อภาวะ","ถาม initial management","ต่อด้วย: กลับบ้านได้แล้วเลือดออกซ้ำ หรือผลชิ้นเนื้อ EIN"],
["False passage ที่ปากมดลูก","มดลูกโตที่วัดตื้นในครั้งแรก"]),
S("endometrial-hyperplasia-ein","Endometrial hyperplasia / EIN",C("SI133 Ro406",1,2,3,4)+C("SI134 Ro403",6),"ถามตั้งแต่ problem list จนถึงเลือกการรักษา",
["เขียน problem list","DDx 3 โรคพร้อมเหตุผลของโรคที่คิดถึงมากที่สุด","Investigation ที่ยืนยัน diagnosis","Complete management","EIN: เลือก hysterectomy หรือยา เพราะอะไร"],
["<b>Problem list</b>: 51 ปี G4P4 → AUB / spotting 1 เดือน · secondary amenorrhea 4 เดือน · DM · s/p postpartum tubal sterilization — ใส่<b>ระยะเวลา</b>ทุกตัว","<b>DDx</b>: endometrial hyperplasia, endometrial carcinoma, endometrial polyp · เหตุผล: อายุ &gt;45 ปี, anovulation → unopposed estrogen, DM","<b>ยืนยัน</b>: fractional curettage ส่งพยาธิ แยก endocervix กับ endometrium (หรือ office biopsy / hysteroscopic biopsy)","<b>Without atypia</b>: LNG-IUS (first choice) หรือ MPA 10–20 mg/day หรือ norethisterone 10–15 mg/day ต่อเนื่อง ≥6 เดือน → biopsy ทุก 6 เดือนจนลบ 2 ครั้งติดกัน (RCOG 2016)","ตัดมดลูกเมื่อกลายเป็น atypia, ไม่ถอยใน 12 เดือน, เป็นซ้ำ, เลือดไม่หยุด, ติดตามไม่ได้","<b>EIN / atypia</b>: <b>total hysterectomy + bilateral salpingectomy</b> เพราะมีบุตรพอ, definitive, มีมะเร็งซ่อนร่วมได้ราว 40%, สาเหตุ anovulation ยังอยู่ · รังไข่คุยรายบุคคล","EIN ที่อยากมีบุตรหรือผ่าไม่ได้: LNG-IUS 52 mg / progestin + biopsy ทุก 3–6 เดือน ไม่หายใน 6–12 เดือนให้ตัดมดลูก","คุม DM ลดน้ำหนัก เลี่ยง unopposed estrogen"],
["secondary amenorrhea 4 months","AUB / spotting 1 month","unopposed estrogen","fractional curettage","with / without atypia","progestin / LNG-IUS + repeat biopsy","total hysterectomy"],
["อย่าเขียน postmenopausal bleeding — ขาดระดูแค่ 4 เดือน ยังไม่ครบ 12 เดือน","คีย์รุ่นพี่ให้ carcinoma เป็นอันดับแรก คลังให้ hyperplasia · เขียนทั้งคู่พร้อมเหตุผลชุดเดียวกันปลอดภัยที่สุด","Pap NILM ไม่ตัดโรคเยื่อบุ","เลือดหยุดหลังขูดไม่ได้แปลว่าหาย","ACOG 2023: ห้าม supracervical hysterectomy และ endometrial ablation ใน EIN"],
["Part 1: 51 ปี DM ขาดระดู 4 เดือนแล้ว spotting → problem list","Part 2: Pap 2 ปีก่อน NILM → DDx + เหตุผล","Part 3: PV เลือดออกจาก os มดลูกปกติ → confirm investigation","Part 4: ผล hyperplasia → complete management"],
["Endometrial carcinoma","Endometrial polyp","AUB-O (perimenopause)","Submucous myoma","Pregnancy"]),
S("tamoxifen-polyp","AUB ขณะใช้ tamoxifen: endometrial polyp",C("SI133 Ro407",1,2,5),"ปัจจัยเสี่ยงซ่อนอยู่ในประวัติ จึงต้องถามยาและมะเร็งเต้านม",
["ซักประวัติเพิ่ม","ส่งตรวจเพิ่มเมื่อรู้ว่าใช้ tamoxifen 5 ปี","2 เดือนหลังมดลูกทะลุ เลือดออกอีก ดูแลอย่างไร"],
["<b>ประวัติ</b> 8 หมวด: เลือดออก, ระดูเดิม, อาการร่วม, G/P และการคุมกำเนิด, <b>ยา</b>, <b>โรคและการผ่าตัด</b>, ครอบครัว, คัดกรองปากมดลูก","<b>Ix</b>: PV / speculum + cervical screening ถ้าถึงกำหนด → UPT → CBC → <b>TVS ± SIS</b> → <b>endometrial sampling / hysteroscopy + directed biopsy</b>","Tamoxifen ทำให้ subendometrial stroma บวมเป็นถุง TVS ดูหนาเกินจริง → SIS / hysteroscopy ช่วยแยก","<b>เลือดออกซ้ำ</b>: ประเมินความรุนแรง + UPT, CBC → TVS ± SIS / Doppler → <b>hysteroscopic polypectomy + ส่งชิ้นเนื้อ</b>","Adhesion → hysteroscopic adhesiolysis · hyperplasia / carcinoma → รักษาตามโรค","ปรึกษา oncologist เรื่อง tamoxifen"],
["tamoxifen","breast cancer s/p mastectomy","TVS ± saline infusion sonography","endometrial sampling","hysteroscopic polypectomy","consult oncologist"],
["ไฟล์เดิมไม่มี UPT และ endometrial sampling — ต้องใส่ทั้งคู่ แม้อายุ &lt;45 ปี เพราะ tamoxifen เป็นกลุ่มเสี่ยงของ RTCOG GY 65-025","<b>ห้ามใช้ estrogen / progestin / LNG-IUS</b> หยุดเลือดในคนเคยเป็นมะเร็งเต้านม","อย่าขูดแบบมองไม่เห็นซ้ำหลังเคยทะลุ"],
["Part 1: 40 ปี เลือดออก 5 วัน → ซักประวัติ","Part 2: เผยว่าเคยเป็นมะเร็งเต้านม กิน tamoxifen → investigation","Part 3: F/C ได้ proliferative endometrium + ชิ้น polyp แล้ว loss of resistance → perforation","Part 4: 2 เดือนต่อมาเลือดออกอีก → management"],
["Residual / recurrent polyp","Endometrial hyperplasia / carcinoma","Intrauterine adhesion","Uterine hematoma / pseudoaneurysm"]),
]
pain=[
S("dermoid-torsion","Torsion of ovarian dermoid cyst",C("SI133 Ro402",1,2,3,4)+C("SI134 Ro408",1,2,3,4,5),"ปวดเฉียบพลัน 4 ชั่วโมงหลังออกแรง ออกสองปีติด",
["ซักประวัติเพิ่ม (10 นาทีใน SI134)","DDx 2–3 โรค พร้อมเหตุผลโรคละ 2","Investigation 2 อย่างพร้อมเหตุผล","Definite / final diagnosis","Treatment","หลังตัดรังไข่ข้างที่เหลือ ร้อนวูบวาบ แนะนำอย่างไร"],
["<b>ประวัติ</b>: เริ่มปวดขณะทำอะไร ตำแหน่ง ร้าว ปวดเป็นพัก → LMP เพศสัมพันธ์ คุมกำเนิด เคย ectopic → ตกขาว ไข้ ก้อนเดิม → GI / urinary → หน้ามืด → ยา ผ่าตัดเดิม มื้อสุดท้าย","<b>DDx</b>: right ovarian cyst torsion (ปวดทันทีเป็นพัก + อาเจียน, ก้อน mobile กดเจ็บ) · ruptured / hemorrhagic cyst (ออกแรง, ช่วง luteal) · right ectopic (เพศสัมพันธ์ คุมไม่สม่ำเสมอ)","<b>Ix</b>: <b>UPT</b> (ตัด ectopic) + <b>TVS with Doppler</b> (whirlpool sign, รังไข่บวม, follicle อยู่ขอบ, free fluid)","<b>Dx ให้ครบ 3 ส่วน</b>: twisted + <b>right</b> + ovarian dermoid cyst (mature cystic teratoma)","<b>Tx</b>: ผ่าตัดฉุกเฉิน laparoscopy → <b>detorsion → ovarian cystectomy เก็บรังไข่</b> แม้สีคล้ำ (ACOG CO 783, 2019) → ล้างช่องท้องถ้าถุงแตก → ดูรังไข่อีกข้าง (สองข้าง 10–15%) → ส่งพยาธิ","Salpingo-oophorectomy เฉพาะเปื่อยยุ่ยเก็บไม่ได้ สงสัยมะเร็ง หรือหมดระดู"],
["sudden onset","twisted right ovarian dermoid cyst","UPT","TVS + Doppler","whirlpool sign","emergency laparoscopy","detorsion + ovarian cystectomy","ovarian preservation"],
["ลืมข้างขวา / ซ้าย = เสียคะแนน","Doppler ยังมี flow ไม่ตัด torsion เพราะมีเลือดเลี้ยงสองทาง","ตัดรังไข่เพียงเพราะสีคล้ำ = ไม่ได้คะแนน","SI134 จดมาแต่คำถาม รายละเอียดเคสและผลตรวจเป็นส่วนที่คลังแต่งเติม"],
["Part 1: ปวดท้องน้อยฉับพลัน 4 ชม. → ประวัติ","Part 2: ปวดขณะ aerobic / ยกของ กดเจ็บ RLQ + adnexa → DDx (± investigation)","Part 3: US twisted dermoid / whirlpool → final diagnosis","Part 4: treatment หรือดูแล surgical menopause หลังตัดรังไข่ข้างสุดท้าย"],
["Ruptured / hemorrhagic corpus luteum cyst","Ectopic pregnancy","PID / tubo-ovarian abscess","Acute appendicitis","Ureteric stone"]),
S("endometriotic-cyst","Endometriotic cyst: รักษา แตก และวางแผนมีบุตร",C("SI133 Ro401",1,2,3,4,5),"เคสยาว 5 ตอน ครบตั้งแต่ก้อนจนถึงคำแนะนำเรื่องบุตร",
["ซักประวัติก้อนท้องน้อย","Provisional 1 + DDx 2","ทางเลือกรักษาทั้งหมด","ปวดท้องรุนแรงมา ER วางแผนอย่างไร","หลังผ่าตัดอยากมีบุตรทันที แนะนำอะไร"],
["<b>ประวัติ</b>: ก้อน (โตเร็ว แข็ง) → ระดูและปวดระดู → ตั้งครรภ์ / ความต้องการบุตร → dyspareunia, dyschezia, infertility → กดเบียด → น้ำหนักลด → ครอบครัวมะเร็ง","<b>Dx</b>: right ovarian endometriotic cyst · DDx functional / hemorrhagic cyst, ovarian neoplasm (dermoid, cystadenoma, carcinoma)","<b>ยา</b>: NSAIDs + first line progestin (<b>dienogest 2 mg/day</b>, DMPA, implant, LNG-IUS) หรือ CHC ต่อเนื่อง → second line GnRH agonist + add-back / GnRH antagonist → aromatase inhibitor","<b>ผ่าตัด</b>: laparoscopic <b>cystectomy</b> เมื่อยาไม่ได้ผล, &gt;3–4 cm ที่มีอาการหรือโตขึ้น, สงสัยมะเร็ง, แตก / บิด → ให้ฮอร์โมนต่อ 18–24 เดือนถ้ายังไม่อยากมีบุตร · hysterectomy ± BSO เป็นทางสุดท้าย","<b>ER</b>: ABC → hCG, CBC, G/M → TVS → คิดถึง ruptured endometrioma → ผ่าตัดด่วนเมื่อ unstable, hemoperitoneum มาก, peritonitis, สงสัยบิดขั้ว → ล้างช่องท้อง + cystectomy","<b>อยากมีบุตร</b>: มีได้เลยเมื่อฟื้นตัว (4–6 สัปดาห์) รีบใน 6–12 เดือน, <b>ไม่ให้ฮอร์โมนกดโรค</b>, folic acid 400 mcg/day, EFI / AMH / semen, ไม่ท้องใน 6–12 เดือน → IUI / IVF"],
["progressive secondary dysmenorrhea","right endometriotic cyst (endometrioma)","ground-glass","dienogest / continuous CHC","GnRH agonist + add-back","laparoscopic ovarian cystectomy","ruptured endometriotic cyst","fertility desire"],
["แยกแผนตาม<b>ความต้องการมีบุตร</b>ทุกครั้ง · TAH + BSO ไม่ใช่คำตอบของทุกคนที่ไม่อยากมีบุตร","ฮอร์โมนไม่เพิ่มโอกาสตั้งครรภ์ (ESHRE 2022)","ลืม hCG ใน ER = เสียคะแนนแม้รู้ว่ามีถุงน้ำเดิม","CA-125 ไม่ใช้วินิจฉัย และไม่ต้อง laparoscopy ก่อนเริ่มยา (ACOG CPG 11, 2026)"],
["Part 1: 30 ปี คลำก้อน 1 เดือน → ประวัติ","Part 2: dysmenorrhea แย่ลง + cystic mass รังไข่ขวา → Dx + DDx","Part 3: treatment options","Part 4: ปวดรุนแรง 2–3 วัน → ER plan","Part 5: ruptured cyst ผ่าแล้ว อยากมีบุตร → advice"],
["Functional / hemorrhagic cyst","Mature cystic teratoma","Cystadenoma / ovarian cancer","ใน ER: torsion, TOA, ruptured ectopic, appendicitis"]),
S("ectopic-pul","Pregnancy of unknown location → right tubal pregnancy",C("SI134 Ro404",1,2,3,4,5,6),"ให้ตัวเลข hCG เทียบ TVS ทีละตอน",
["ขาดระดู DDx 2","Investigation 3 อย่าง","UPT บวก TVS มดลูกว่าง ส่งอะไรต่อ","แปลผล β-hCG 2,000 และวางแผน","Diagnosis เมื่อ hCG 3,250 + adnexal mass 2.5 cm","Treatment options พร้อมเหตุผล"],
["<b>DDx</b>: pregnancy (intrauterine / ectopic) และ anovulation / PCOS · <b>Ix</b>: UPT → TVS → TSH + prolactin","มดลูกว่าง → <b>quantitative serum β-hCG + ซ้ำ 48 ชม.</b> + CBC, Rh","<b>2,000</b> ต่ำกว่า discriminatory level (ศิริราช 3,510 · ACOG PB 193 สูงถึง 3,500) = <b>PUL</b> → stable: ซ้ำ hCG 48 ชม. + TVS + สอนอาการเตือน ยังไม่ให้ MTX / ขูดมดลูก","ครรภ์ปกติขึ้นอย่างน้อย 49% (&lt;1,500), 40% (1,500–3,000), 33% (&gt;3,000) ใน 48 ชม.","<b>Dx</b>: <b>unruptured right tubal pregnancy</b>","<b>MTX 50 mg/m² IM single dose</b>: stable, ไม่แตก, ก้อน &lt;3.5 cm (ACOG 4 cm), hCG &lt;5,000, ไม่มี FHB, มาติดตามได้ → ตรวจ CBC, Cr, LFT ก่อน → hCG day 4 กับ 7 ต้องลด ≥15% แล้วตามทุกสัปดาห์จนลบ","<b>ผ่าตัด</b> (laparoscopy): unstable, แตก, FHB, ก้อน ≥3.5 cm, hCG ≥5,000, ห้ามใช้ / ล้มเหลวจาก MTX, ติดตามไม่ได้ · salpingectomy เมื่ออีกข้างปกติ · salpingostomy เมื่ออีกข้างเสียและยังอยากมีบุตร"],
["pregnancy of unknown location","serum β-hCG repeat in 48 hours","discriminatory level","unruptured right tubal pregnancy","methotrexate 50 mg/m² IM","hCG day 4 and 7 decrease ≥15%","salpingectomy / salpingostomy"],
["2,000 → 3,250 คือเพิ่ม 62.5% เกินขั้นต่ำของครรภ์ปกติ ห้ามอ้างว่าขึ้นช้า ให้ใช้ภาพ TVS เป็นเหตุผลหลัก","อย่าลืมข้างขวา","Expectant ไม่เหมาะเมื่อ hCG กำลังขึ้น","ห้ามเริ่มด้วย progesterone challenge ก่อนตัดการตั้งครรภ์","ช่วง MTX งด folic acid, NSAIDs, แอลกอฮอล์, เพศสัมพันธ์ และเว้นตั้งครรภ์ ≥3 เดือน"],
["Part 1: 25 ปี G0 ขาดระดู ปวดหน่วง → DDx + Ix","Part 2: UPT บวก มดลูกว่าง → ส่งต่ออะไร","Part 3: hCG 2,000 → แปลผล + management","Part 4: 48 ชม. 3,250 + adnexal mass → diagnosis","Part 5: treatment options"],
["Early intrauterine pregnancy","Early pregnancy loss","Corpus luteum cyst","PCOS / anovulation"]),
S("germ-cell-mass","ก้อนรังไข่โตเร็วในหญิงอายุน้อย",C("SI134 Ro402",1,2),"ข้อมูลอายุน้อย + โตเร็ว + น้ำหนักลด ชี้กลุ่ม germ cell",
["เขียน problem list (6 นาที)","DDx 3 + investigation 2"],
["<b>Problem list</b>: (1) rapidly enlarging painless abdominopelvic mass 2 เดือน (ส้ม → มะพร้าว) (2) weight loss 10 kg ใน 2 เดือน + anorexia · ใส่ pertinent negatives","<b>DDx</b>: (1) <b>malignant ovarian germ cell tumor</b> (dysgerminoma, immature teratoma, yolk sac) (2) mature cystic teratoma (3) epithelial tumor เช่น mucinous cystadenoma / borderline — ระบุ<b>ข้างขวา</b>","<b>Ix</b>: (1) pelvic ultrasound TVS + <b>TAS</b> (ก้อน 15 cm) (2) tumor markers <b>AFP, hCG, LDH</b> ± CA-125, CEA","AFP = yolk sac · hCG = choriocarcinoma · LDH = dysgerminoma · CA-125 = epithelial"],
["rapidly enlarging mass","weight loss 10 kg in 2 months","right ovarian tumor","malignant germ cell tumor","AFP, β-hCG, LDH","pelvic ultrasound"],
["Problem list ให้เขียนปัญหา ไม่ใช่ชื่อโรค และต้องมีอัตราการโต","ผิวเรียบ ขยับได้ ไม่มี ascites ไม่ตัดมะเร็ง","มดลูกไม่โตและแยกจากก้อน → ไม่ตอบโรคของมดลูกเป็นหลัก"],
["Part 1: 22 ปี ก้อนโตเร็ว น้ำหนักลด → problem list","Part 2: ก้อน firm 15 cm adnexa ขวา แยกจากมดลูก → DDx + investigation"],
["Dysgerminoma / yolk sac tumor / immature teratoma","Mature cystic teratoma","Mucinous cystadenoma / borderline","Fibroma","Pedunculated subserous myoma"]),
]
amen=[
S("asherman","Asherman syndrome",C("SI133 Ro408",5)+C("SI134 Ro401",5,6),"โครงเคสเดียวกันสองปี เปลี่ยนแค่ค่า FSH / E2",
["E+P challenge ลบ FSH / E2 ปกติ วินิจฉัยอะไร เพราะอะไร","ทำอะไรต่อ","หัตถการเดียวที่ทั้งยืนยันและรักษา"],
["<b>Dx</b>: Asherman syndrome (intrauterine adhesions)","เหตุผล 4 ตัว: เคย<b>ขูดมดลูก</b> · <b>E+P challenge ลบ</b> = เยื่อบุ / ทางออกผิดปกติ · <b>FSH, E2 ปกติ</b> = HPO axis และรังไข่ทำงาน · UPT ลบ, TSH / prolactin ปกติ","<b>Hysteroscopy with hysteroscopic adhesiolysis</b> = gold standard ทั้งวินิจฉัยและรักษา (AAGL / ESGE 2017)","หลังเลาะ: balloon / catheter หรือ hyaluronic acid gel ± estrogen → ประเมินโพรงซ้ำหลัง 2–3 รอบ","คำปรึกษา: เป็นซ้ำ 30–66% · ตั้งครรภ์เสี่ยงแท้ง คลอดก่อนกำหนด placenta accreta"],
["Asherman syndrome","intrauterine adhesion","history of uterine curettage","E+P challenge test negative","normal FSH and estradiol","hysteroscopic adhesiolysis"],
["HSG / SIS เห็นได้แต่รักษาไม่ได้ จึงไม่ใช่คำตอบของ ‘ทั้งยืนยันและรักษา’","เขียนแค่ hysteroscopy ไม่มี adhesiolysis ได้คะแนนบางส่วน","TVS ปกติไม่ตัดโรค · ห้าม blind D&C ซ้ำ","คีย์รุ่นพี่ปีแรกไม่ได้ตอบส่วน ‘ทำอะไรต่อ’"],
["ขาดระดู 1 ปี เคยขูดมดลูก เคยรกเกาะต่ำ → progesterone challenge ลบ","E+P challenge ลบ + FSH 3–8, E2 120–150 → diagnosis + เหตุผล","ถามขั้นต่อไป / หัตถการที่ยืนยันและรักษา"],
["Primary ovarian insufficiency (FSH สูง)","Hypothalamic amenorrhea / Sheehan (E2 ต่ำ)","PCOS (PCT ควรบวก)","Cervical stenosis (ปวดเป็นรอบ + hematometra)"]),
S("surgical-menopause","Surgical menopause อายุ 34 ปี",C("SI134 Ro408",5),"ตอนท้ายของเคส torsion ที่เหลือรังไข่ข้างเดียว",
["หลังผ่าตัดร้อนวูบวาบ นอนไม่หลับ แนะนำอย่างไร (6 นาที)"],
["อธิบาย: ไม่มีรังไข่ทั้งสองข้าง → estrogen ลดทันที = <b>surgical menopause</b>","ตัดข้อห้าม: มะเร็งเต้านม, VTE / stroke, โรคตับรุนแรง, เลือดออกไม่ทราบสาเหตุ","<b>ยังมีมดลูก → estrogen + progestogen</b> เช่น transdermal estradiol 100 µg/day + micronized progesterone 200 mg ก่อนนอน 12 วันต่อเดือน จนถึงอายุหมดระดูธรรมชาติราว 50–51 ปี","ใช้ฮอร์โมนไม่ได้: SSRI / SNRI หรือ neurokinin receptor antagonist (ACOG CPG 13, 2026)","พฤติกรรม: ห้องเย็น เลี่ยงกาแฟ แอลกอฮอล์ อาหารเผ็ด · calcium, vitamin D, weight-bearing exercise, BMD, หัวใจ","บุตร: มดลูกยังอยู่ → ไข่บริจาค · ดูแลจิตใจ · นัด 4–12 สัปดาห์"],
["surgical menopause","estrogen + progestogen (intact uterus)","until natural age of menopause","contraindication to estrogen","bone health"],
["ให้แต่ยานอนหลับหรือบอกว่าหายเอง = ไม่ได้คะแนน","ลืม progestogen ทั้งที่ยังมีมดลูก","รายละเอียดผ่าตัดเป็นส่วนที่คลังแต่งเติม ถ้าโจทย์บอกว่าตัดมดลูกด้วย ให้ estrogen อย่างเดียว"],
["ผ่าตัด torsion → ตัดรังไข่ข้างสุดท้าย เก็บมดลูก","หลังผ่าตัด hot flush รุนแรง → advice"],
["ไข้ / ติดเชื้อหลังผ่าตัด","Thyrotoxicosis"]),
]
case=dict(tag="gyn",style="case",title="Gynecology",intro="<ul><li>เคสที่ออก: <b>AUB</b> (PCOS / EIN / tamoxifen), <b>uterine perforation</b>, <b>torsion ของ dermoid</b>, <b>endometriotic cyst</b>, <b>ectopic / PUL</b>, <b>Asherman syndrome</b>, <b>ก้อนรังไข่ในวัยรุ่น</b></li><li>ลำดับคำถามแทบเหมือนกัน: ประวัติเพิ่ม → DDx 2–3 โรค → investigation 2–3 อย่าง → final diagnosis → management → ภาวะแทรกซ้อนหรือคำแนะนำ</li><li>เคสเดิมกลับมาซ้ำใน SI133 และ SI134 (หญิง 45 ปีจากอเมริกา, ปวดเฉียบพลัน 4 ชั่วโมง, amenorrhea หลังขูดมดลูก)</li><li>สามอย่างที่เสียคะแนนบ่อย: ลืม <b>UPT</b>, ลืม<b>ระบุข้าง</b>, ไม่แยกแผนตาม<b>ความต้องการมีบุตร</b></li></ul>",
groups=fin([dict(title="เลือดออกผิดปกติและภาวะแทรกซ้อนจากหัตถการ",sections=aub),dict(title="ก้อนปีกมดลูกและปวดท้องเฉียบพลัน",sections=pain),dict(title="ขาดระดูและขาดฮอร์โมน",sections=amen)]))
out("case_gyn",esc(case),"meq")

mass=[
S("seq-ectopic","เลือดออกไตรมาสแรก + ก้อนปีกมดลูกขวา",K("SI133 Ro401","SEQ 2",1,2)+K("SI133 Ro408","SEQ 2",1),"โจทย์เดียวกันออกสองรอบในปีเดียว",
["ครรภ์ 6–8 สัปดาห์ เลือดออก + right adnexal mass → provisional 1, DDx 2, investigation 2 พร้อมบอกว่าแต่ละอย่างบอกอะไร"],
["<b>Provisional</b>: unruptured <b>right tubal (ectopic) pregnancy</b>","<b>DDx</b>: threatened / incomplete abortion ร่วมกับ corpus luteum cyst · early IUP + corpus luteum cyst (หรือ ruptured / hemorrhagic corpus luteum) · molar pregnancy + theca lutein cyst","<b>TVS</b>: หาถุงในมดลูก, ก้อน, FHB, free fluid","<b>Quantitative β-hCG</b>: แปลคู่ TVS, ซ้ำ 48 ชม., ใช้เลือก MTX / ผ่าตัด","เพิ่ม CBC, blood group, Rh · unstable ไม่รอผล ไปผ่าตัด"],
["right tubal pregnancy, unruptured","corpus luteum cyst","transvaginal ultrasound","serum quantitative β-hCG","repeat 48 hours"],
["เกณฑ์ hCG ที่ควรเห็นถุงต่างกันตามแหล่ง: แผนภูมิศิริราชฉบับหนึ่ง 2,000 · สไลด์อีกชุด 3,510 · ACOG PB 193 เผื่อถึง 3,500 — เขียนแหล่งกำกับ","มีอาการและก้อนแล้วทำ TVS ทันที ไม่รอ hCG ถึงเกณฑ์","ไม่ให้ ectopic เป็นโรคแรก = ไม่ได้คะแนน"]),
S("seq-endometrioma-treatment","Secondary dysmenorrhea + ground-glass: รักษา 2 วิธี",K("SI133 Ro404","SEQ 2",1)+K("SI134 Ro401","SEQ 2",1,2),"เคส 38 ปีทำหมันแล้วออกสองปีติด",
["38 ปี ผ่าคลอด + ทำหมัน ปวดระดูมากขึ้น → DDx 2","US ground-glass ที่รังไข่ซ้าย → บอกการรักษา 2 วิธี"],
["<b>DDx</b>: endometriosis และ adenomyosis","<b>Dx</b>: left ovarian endometrioma","<b>วิธีที่ 1 ยา</b>: NSAIDs (mefenamic acid 500 mg tid pc) + dienogest 2 mg/day หรือ LNG-IUS 52 mg หรือ DMPA 150 mg IM ทุก 12 สัปดาห์ หรือ COC ต่อเนื่อง → ติดตามอาการ + TVS 3–6 เดือน · second line GnRH agonist + add-back","<b>วิธีที่ 2 ผ่าตัด</b>: laparoscopic left <b>ovarian cystectomy</b> + ตัด / จี้รอยโรค เมื่อยาไม่ได้ผล, &gt;3–4 cm หรือโตขึ้น, สงสัยมะเร็ง → ฮอร์โมนต่อ 18–24 เดือน","Definitive (มีบุตรพอและแบบอนุรักษ์ไม่ได้ผล): total hysterectomy + left salpingo-oophorectomy พยายามเก็บรังไข่ขวา"],
["secondary dysmenorrhea","endometriosis / adenomyosis","left endometrioma","dienogest / LNG-IUS","laparoscopic ovarian cystectomy"],
["เจาะดูดถุงอย่างเดียว = ไม่ได้คะแนน เพราะเป็นซ้ำสูง","ยา 2 ชนิดไม่นับเป็น 2 วิธี ต้องมีทั้งยาและผ่าตัด","ทำหมันแล้วยังใช้ฮอร์โมนได้ เพราะใช้รักษา","Primary dysmenorrhea ผิด เพราะเพิ่งเริ่มปวดในวัย 38 ปี"]),
S("seq-endometriosis-drugs","Pelvic endometriosis: วินิจฉัยและยา 5 ตัว",K("SI133 Ro407","SEQ 2",1,2),"CDS nodularity เป็นคำใบ้",
["28 ปี ปวดระดูจนทำงานไม่ได้ PV/PR พบ CDS nodularity US ปกติ → diagnosis","ยา 5 ชนิดที่ใช้รักษาได้"],
["<b>Dx</b>: pelvic endometriosis (clinical diagnosis) — US ปกติไม่ตัดโรค","<b>ยา 5 ตัว</b>: NSAIDs · COC · progestin (dienogest 2 mg/day, DMPA 150 mg IM ทุก 3 เดือน) · LNG-IUS 52 mg · GnRH agonist + add-back","สำรอง: GnRH antagonist, implant, danazol, aromatase inhibitor (คู่กับยากดรังไข่)"],
["pelvic endometriosis","cul-de-sac nodularity","NSAIDs","COC","dienogest / DMPA","LNG-IUS","GnRH agonist with add-back"],
["Copper IUD และ estrogen เดี่ยวผิด","SPRM ยังอยู่ในการวิจัย ไม่ควรเขียน","ไม่ต้อง laparoscopy ก่อนเริ่มยา (ACOG CPG 11, 2026 · ESHRE 2022)"]),
S("seq-acute-pain-ddx","ปวดเฉียบพลัน + left adnexal mass 6 cm: DDx 4",K("SI133 Ro406","SEQ 2",1),"ต้องเขียนข้างและ complication",
["20 ปี โสด ปวดท้องน้อย 6 ชม. PR พบ left adnexal mass 6 cm กดเจ็บมาก → DDx 4"],
["1) <b>Torsion of left ovarian cyst / tumor</b> (dermoid) 2) <b>ruptured left corpus luteum / hemorrhagic cyst</b> 3) ruptured left dermoid หรือ endometrioma 4) left tubal ectopic pregnancy","ตรวจต่อ: UPT, CBC, US (transrectal / transabdominal ในคนไม่เคยมีเพศสัมพันธ์)"],
["torsion of left ovarian cyst","ruptured corpus luteum cyst","left side specified","ectopic pregnancy"],
["บอกแค่ชื่อถุงน้ำโดยไม่บอก torsion / rupture ได้คะแนนบางส่วน","ไฟล์ขีดฆ่าการตั้งครรภ์เพราะโสด แต่คลังให้คง ectopic ไว้และตัดด้วย UPT"]),
S("seq-torsion-types","ถุงน้ำชนิดใดบิดขั้วได้",K("SI134 Ro408","SEQ 1",1),"ถามความรู้ตรงตัว",
["25 ปี cystic mass → cystic mass ใดเกิด torsion ได้"],
["ลักษณะ: เคลื่อนที่ได้ มีขั้ว ขนาด <b>≥5 cm</b>","<b>Dermoid</b> (คิดถึงมากที่สุด) · functional cyst (follicular, corpus luteum) · serous / mucinous cystadenoma · paratubal cyst, hydrosalpinx","<b>บิดยาก</b>: endometrioma, TOA, มะเร็งลุกลาม เพราะมีพังผืดยึด"],
["mature cystic teratoma","mobile, > 5 cm","functional cyst","cystadenoma","not endometrioma"],
["ตอบ endometrioma หรือ TOA เป็นหลัก = ไม่ได้คะแนน","ก้อนใหญ่จนเต็มอุ้งเชิงกรานกลับหมุนยาก"]),
]
ops=[
S("seq-pfannenstiel-vs-midline","Low midline เทียบ Pfannenstiel",K("SI134 Ro401","SEQ 1",1),"ต่อยอดจากคำถามชั้นผนังหน้าท้องของปีก่อน",
["บอกข้อดีข้อเสียของ low midline เทียบกับ Pfannenstiel"],
["<b>ข้อดี</b>: เข้าเร็ว (ฉุกเฉิน) · เห็นกว้าง · ขยายเหนือสะดือได้ (ก้อนใหญ่, surgical staging) · เลือดออกน้อยเพราะผ่าน linea alba · เสี่ยง ilioinguinal / iliohypogastric nerve น้อย","<b>ข้อเสีย</b>: ปวดมากกว่า รบกวนการหายใจลึก · fascial dehiscence มากกว่า · incisional hernia มากกว่า · แผลเป็นเห็นชัด"],
["rapid entry","better exposure","extendable for surgical staging","wound dehiscence","incisional hernia","cosmetic"],
["เขียนให้ครบ<b>ทั้งสองฝั่ง ฝั่งละ ≥3</b> และเขียนเชิงเปรียบเทียบ","สลับแผลกัน = ไม่ได้คะแนน"]),
S("seq-tah-bso-anatomy","TAH-BSO ผ่าน Pfannenstiel: ชั้น เอ็น หลอดเลือด",K("SI133 Ro402","SEQ 1",1,2,3),"กายวิภาคผ่าตัดเขียนตามลำดับ",
["ผ่านผนังหน้าท้องชั้นใดบ้างตามลำดับ","ตัด ligament ใด","ตัดหลอดเลือดใด และต้องระวังเส้นใด"],
["<b>7 ชั้น</b>: skin → subcutaneous (Camper, Scarpa) → <b>anterior rectus sheath</b> → rectus abdominis (<b>แยกแนวกลาง ไม่ตัด</b>) → transversalis fascia → preperitoneal fat → parietal peritoneum","ไม่ผ่าน posterior rectus sheath เพราะอยู่<b>ใต้ arcuate line</b>","<b>Ligament</b>: round, <b>infundibulopelvic</b>, broad, uterosacral, cardinal (Mackenrodt)","<b>ตัด</b>: ovarian vessels (ใน IP ligament), uterine vessels (ระดับ internal os) · ผนังหน้าท้อง superficial epigastric","<b>ระวัง</b>: inferior epigastric vessels · <b>ureter</b> ที่ pelvic brim และใต้ uterine artery (ห่าง cervix ราว 1.5–2 cm)"],
["anterior rectus sheath","below arcuate line, no posterior sheath","infundibulopelvic ligament","cardinal and uterosacral ligament","ovarian artery","uterine artery","inferior epigastric vessels"],
["ทำ BSO ต้องตัด IP ไม่ใช่ utero-ovarian ligament (อันนั้นใช้เมื่อเก็บรังไข่)","Maylard = ตัด rectus ขวาง และต้องผูก inferior epigastric · Cherney = ตัดเอ็นที่ pubis"]),
S("seq-palm-coein","PALM-COEIN: 4 สาเหตุ AUB ในหญิงอ้วน",K("SI134 Ro402","SEQ 1",1),"ให้ BMI และประวัติระดูเป็นคำใบ้",
["45 ปี BMI 40 ระดูไม่สม่ำเสมอตั้งแต่ menarche มี AUB → 4 สาเหตุตาม FIGO"],
["<b>AUB-O</b>: chronic anovulation / PCOS · <b>AUB-M</b>: hyperplasia / carcinoma จาก unopposed estrogen (aromatase ในไขมัน) · <b>AUB-P</b>: endometrial polyp · <b>AUB-L</b> (หรือ AUB-A)","P polyp, A adenomyosis, L leiomyoma, M malignancy / hyperplasia · C coagulopathy, O ovulatory, E endometrial, I iatrogenic, N not otherwise classified","แผน: UPT, CBC, TVS, <b>endometrial sampling</b>"],
["AUB-O","AUB-M","AUB-P","AUB-L","unopposed estrogen"],
["ขาด AUB-M ได้คะแนนไม่เต็ม","เขียนเหตุผลที่โยงกับ BMI และ anovulation ทุกตัว"]),
]
inf=[
S("seq-discharge","ลักษณะตกขาว 4 โรค",K("SI133 Ro406","SEQ 3",1),"จำคำสำคัญโรคละวลี",
["บรรยาย discharge ของ BV, trichomoniasis, VVC, gonorrhea"],
["<b>BV</b>: thin, homogeneous, whitish-gray, fishy odor · pH &gt;4.5 · clue cells","<b>Trichomoniasis</b>: yellow-green, <b>frothy</b>, profuse, malodorous · strawberry cervix · motile trichomonads","<b>VVC</b>: thick white <b>curd-like</b> เกาะผนัง ไม่มีกลิ่น คัน · pH ปกติ · pseudohyphae","<b>Gonorrhea</b>: yellow-green <b>mucopurulent จาก endocervix</b> · ยืนยันด้วย NAAT"],
["thin homogeneous gray-white","fishy odor","frothy yellow-green","curd-like / cottage cheese","mucopurulent endocervical discharge"],
["บอกแต่สีไม่พอ ต้องมีเนื้อและกลิ่น","Trichomonas กับ gonorrhea สีเหมือนกัน: แยกที่ frothy กับ แหล่งจาก cervix"]),
S("seq-wet-smear","Wet smear: อุปกรณ์และโรคที่วินิจฉัยได้",K("SI133 Ro407","SEQ 3",1,2),"คะแนน 60 + 40 แจกตามรายการ",
["รายการอุปกรณ์ทำ wet smear","โรคที่วินิจฉัยได้ด้วย wet smear"],
["<b>อุปกรณ์</b>: speculum, cotton swab, test tube + NSS, slide + coverslip, <b>0.9% NSS</b>, <b>10% KOH</b>, microscope (10× / 40×) ± pH paper","NSS เห็น clue cells, motile trichomonads, WBC · KOH เห็น pseudohyphae / budding yeast และ whiff test","<b>โรค</b>: BV (clue cells ≥20%), trichomoniasis, VVC","อ่านภายในราว 10 นาที ก่อน Trichomonas หยุดเคลื่อนไหว"],
["speculum","cotton swab","slide and coverslip","normal saline","10% KOH","microscope","bacterial vaginosis, trichomoniasis, candidiasis"],
["Gonorrhea / chlamydia วินิจฉัยด้วย wet smear ไม่ได้","ความไวของ trichomonas เพียง 44–68% ผลลบให้ส่ง NAAT","ลืมน้ำยาตัวใดตัวหนึ่งเสียคะแนน"]),
S("seq-vaginal-suppository","สอนใช้ยาเหน็บรักษา candidiasis",K("SI133 Ro403","SEQ 3",1),"ตอบเป็นขั้นตอนเหมือนสอนผู้ป่วย",
["อธิบายวิธีเหน็บยาทีละขั้น สิ่งที่ควรเลี่ยง และเมื่อไรต้องกลับมา"],
["<b>ก่อน</b>: ก่อนนอน ปัสสาวะ ล้างมือ ล้างภายนอกซับแห้ง แกะเม็ดยา","<b>เหน็บ</b>: นอนหงายชันเข่าแยกขา ดันยาลึกที่สุด","<b>หลัง</b>: นอนต่ออย่างน้อย 5 นาทีหรือหลับเลย ล้างมือ ใส่แผ่นอนามัย","<b>ใช้ครบ</b>: clotrimazole 500 mg ครั้งเดียว หรือ 100 mg คืนละเม็ด 6–7 คืน","<b>เลี่ยง</b>: สวนล้าง เพศสัมพันธ์ tampon · ยาฐานน้ำมันทำให้ถุงยาง latex เสื่อม","<b>กลับมา</b>: แสบบวมมากขึ้น ไม่ดีขึ้นหลังครบ เป็นซ้ำใน 2 เดือน ไข้ ปวดท้องน้อย"],
["wash hands","before bedtime","lithotomy-like position, insert deeply","complete the course","no douching","abstain from intercourse","return if not improved"],
["ให้แต่วิธีเหน็บโดยไม่มีข้อควรเลี่ยงและ follow-up ได้คะแนนบางส่วน","คู่นอนไม่ต้องรักษา ยกเว้นมี balanitis"]),
S("seq-herpes-treatment","Herpes genitalis: รักษาแบบละเอียด",K("SI134 Ro408","SEQ 2",1),"ต้องมีชื่อยา ขนาด จำนวนวัน",
["Vesicle ที่อวัยวะเพศ น่าจะเป็น herpes → เขียนการรักษา ชื่อยาและขนาด"],
["<b>ครั้งแรก 7–10 วัน</b>: acyclovir 400 mg tid หรือ valacyclovir 1 g bid หรือ famciclovir 250 mg tid","<b>เป็นซ้ำ</b> (เริ่มใน 1 วัน): acyclovir 800 mg bid 5 วัน หรือ tid 2 วัน · valacyclovir 500 mg bid 3 วัน หรือ 1 g วันละครั้ง 5 วัน","<b>Suppressive</b>: acyclovir 400 mg bid","<b>รุนแรง</b>: acyclovir 5–10 mg/kg IV q 8 h","ดูแลแผล ยาแก้ปวด เฝ้า urinary retention · งดเพศสัมพันธ์จนแผลหาย ถุงยาง แจ้งคู่ · ตรวจ HIV, syphilis · นัด 7 วัน","ตั้งครรภ์: กดโรคตั้งแต่ 36 สัปดาห์ (acyclovir 400 mg tid หรือ valacyclovir 500 mg bid) · มีแผล / prodrome ตอนเจ็บครรภ์ → ผ่าคลอด"],
["acyclovir 400 mg PO tid 7–10 days","valacyclovir 1 g bid","suppressive therapy","partner counseling","screen HIV and syphilis"],
["ไฟล์เดิมเขียน valganciclovir ในการเป็นซ้ำ — ที่ถูกคือ <b>valacyclovir</b>","ยาทา acyclovir อย่างเดียว = ไม่ได้คะแนน","ยาไม่กำจัดเชื้อแฝง ต้องบอกว่าเป็นซ้ำได้และแพร่ได้แม้ไม่มีแผล"]),
]
con=[
S("seq-coc","COC แผง 21 เม็ด: วิธีกิน ลืมยา กลไก",K("SI134 Ro403","SEQ 2",1,2,3),"คะแนน 40 + 30 + 30",
["วิธีกินยาคุม 21 เม็ด","ลืม 1 เม็ดทำอย่างไร","กลไกการออกฤทธิ์"],
["<b>ก่อนเริ่ม</b>: วัด BP, ตัดข้อห้าม estrogen (VTE, migraine with aura, สูบบุหรี่อายุ ≥35 ปี)","<b>เริ่มใน 5 วันแรกของระดู</b> (ช้ากว่านั้นใช้ถุงยาง 7 วัน) → วันละเม็ดเวลาเดิม 21 วัน → <b>เว้น 7 วัน</b> → เริ่มแผงใหม่วันที่ 8 แม้ระดูยังไม่หมด","<b>ลืม 1 เม็ด</b>: กินทันทีที่นึกได้ เม็ดต่อไปเวลาเดิม ไม่ต้อง backup","<b>ลืม ≥2 เม็ด</b>: กินเม็ดล่าสุด ทิ้งที่เหลือ กินต่อ + ถุงยาง 7 วัน · สัปดาห์ที่ 3 ต่อแผงใหม่ไม่เว้น","<b>กลไก</b>: ยับยั้งตกไข่ (E กด FSH, P กด LH surge) · มูกปากมดลูกข้น · เยื่อบุบาง","อาการอันตราย: ปวดน่อง เจ็บอก หอบ ปวดศีรษะรุนแรง ตามัว"],
["start within first 5 days","21 days on, 7 days off","take missed pill as soon as remembered","no backup for one missed pill","inhibit ovulation","thicken cervical mucus","endometrial thinning"],
["คีย์ลายมือไม่บอกวันเริ่ม — เสียคะแนนได้","ห้ามรอระดูหมดก่อนเริ่มแผงใหม่ · ห้ามให้กินต่อเนื่องแบบแผง 28 เม็ด"]),
S("seq-cu-iud","Copper IUD หลังคลอด 6 สัปดาห์",K("SI134 Ro404","SEQ 1",1,2,3),"คะแนน 40 + 30 + 30",
["Cu-IUD มีกี่ชนิด อยู่ได้กี่ปี","ผลข้างเคียง / complication 3 อย่าง","ข้อห้าม 3 อย่าง"],
["<b>TCu380A</b> รูปตัว T = <b>10 ปี</b> · <b>Multiload Cu375</b> แขนโค้ง = <b>5 ปี</b>","<b>ผลข้างเคียง</b>: ระดูมาก / นาน, ปวดระดู, expulsion · PID (เสี่ยง 20 วันแรก), perforation ราว 1 ใน 1,000","<b>ข้อห้าม</b>: ตั้งครรภ์ / สงสัย · current PID หรือ purulent cervicitis, ติดเชื้อหลังคลอด · เลือดออกผิดปกติไม่ทราบสาเหตุ · โพรงมดลูกผิดรูป · มะเร็งปากมดลูก / เยื่อบุที่รอรักษา · Wilson disease / แพ้ทองแดง","หลังคลอด ≥4 สัปดาห์ = US MEC 2024 category 1 ให้นมได้"],
["Copper T 380A 10 years","Multiload 375 5 years","heavy menstrual bleeding","dysmenorrhea","expulsion","pregnancy","current PID","unexplained vaginal bleeding"],
["ให้นม ไม่เคยมีบุตร วัยรุ่น เคย ectopic <b>ไม่ใช่ข้อห้าม</b>","สิว น้ำหนักขึ้น ระดูขาด = ผลของฮอร์โมน ไม่ใช่ห่วงทองแดง","LNG-IUS ไม่นับเป็น Cu-IUD"]),
]
seq=dict(tag="gyn",style="seq",title="Gynecology",intro="<ul><li>Long answer แบบถามตรง: <b>DDx + investigation</b>, <b>การรักษา 2 วิธี / ยา 5 ตัว</b>, <b>กายวิภาคผ่าตัด</b>, <b>ตกขาวและ wet smear</b>, <b>คำแนะนำคุมกำเนิดและการใช้ยา</b></li><li>ที่ออกซ้ำแล้ว: เลือดออกไตรมาสแรก + adnexal mass, endometrioma ในหญิงทำหมันแล้ว, แผล Pfannenstiel</li><li>ตอบเป็นรายการมีเลขลำดับให้ครบจำนวนที่ถาม พร้อมเหตุผลสั้น ระบุ<b>ข้าง</b> และ<b>ชื่อยา + ขนาด + ระยะเวลา</b></li></ul>",
groups=fin([dict(title="ก้อนปีกมดลูกและปวดระดู",sections=mass),dict(title="กายวิภาคผ่าตัดและ AUB",sections=ops),dict(title="ตกขาวและการติดเชื้อ",sections=inf),dict(title="คุมกำเนิด",sections=con)]))
out("seq_gyn",esc(seq),"meq")
