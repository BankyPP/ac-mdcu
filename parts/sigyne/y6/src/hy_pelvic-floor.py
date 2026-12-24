# สร้าง si/data_obgyn/sum_mcq_pelvic-floor.js
import sys,re,os
os.chdir(os.path.abspath(os.path.dirname(__file__)+"/../../../.."));sys.path.insert(0,"parts/sigyne/y6")
from hylib import groups,out
TAG="Pelvic floor";GR=groups(TAG)
def G(*n): return [k for i in n for k in GR[i]]
def S(id,title,mem,trend,asked,pattern,pearls): return dict(id=id,title=title,trend=trend,asked=asked,pattern=pattern,pearls=pearls,members=G(*mem))
rot=lambda ks:len({k.rsplit("|",1)[0] for k in ks})
def fin(gs):
    for g in gs: g["sections"].sort(key=lambda s:-rot(s["members"]))
    gs.sort(key=lambda g:-rot([k for s in g["sections"] for k in s["members"]]));return gs
def esc(o):
    if isinstance(o,str): return re.sub(r"<(?=[\s\d=≥≤])","&lt;",o)
    if isinstance(o,list): return [esc(x) for x in o]
    return {k:(v if k=="members" else esc(v)) for k,v in o.items()} if isinstance(o,dict) else o

pop=[
S("popq-staging","อ่านตาราง POP-Q: compartment + stage",(6,17,19,21,26,41,45,49),"ออกทุกปีตั้งแต่ SI127 เปลี่ยนแค่ตัวเลข",
["ก้อนยื่น + ท้องผูก, Ap +2 Bp +2, TVL 6 → posterior compartment stage 3","Aa +2 Ba +2 C −2 TVL 6 หรือ Ba +3 C −1 TVL 6 → anterior compartment stage 3","Ba +1 เป็นจุดต่ำสุด → anterior stage 2","C +1 ผนังหน้า / หลังอยู่เหนือ hymen → apical stage 2 · C +3 (TVL 8) → apical stage 3"],
["Hymen = 0 · ลบ = อยู่ข้างใน · บวก = พ้นออกมา · หน่วย cm","ตารางเรียง <b>Aa | Ba | C</b> / <b>gh | pb | TVL</b> / <b>Ap | Bp | D</b>","Aa, Ba = anterior · C (cervix / cuff), D (posterior fornix) = apical · Ap, Bp = posterior","ทำสองขั้น: หา<b>จุดที่ต่ำที่สุด</b> → ได้ compartment → เทียบ stage","Stage 1: ต่ำสุดยังสูงกว่า −1 · <b>Stage 2: −1 ถึง +1</b> (รวมปลายทั้งสอง) · <b>Stage 3: &gt;+1 แต่ &lt;TVL−2</b> · <b>Stage 4: ≥TVL−2</b>","ตัวอย่าง TVL 6 → เส้น stage 4 = +4 · TVL 8 → +6 · TVL 9 → +7"],
["พ้น hymen แล้วไม่ได้แปลว่า stage 3 เสมอ: +1 ยังเป็น stage 2","ท้องผูกชวนให้เลือก posterior แต่ถ้า Ba เป็นจุดต่ำสุดต้องตอบ anterior — ตัวเลขชนะอาการ","มีสอง compartment หย่อน ให้ตอบตัวที่ต่ำที่สุด","ตัวเลขที่จำมาบางปีขัดกันเอง (D ต่ำกว่า C เป็นไปไม่ได้) และบางข้อเป็นค่าที่แต่งไว้ฝึก ให้ฝึกคำนวณ TVL−2 อย่าจำคำตอบ"]),
S("pop-mechanism","กลไกการเกิด POP หลังคลอด",(1,),"SI124–126 ออกซ้ำมากที่สุดในหมวดด้วยช้อยเดิม",
["G3P2 คลอด prolonged second stage + forceps / vacuum แล้วเกิด POP → most important mechanism = levator ani tear with pudendal nerve injury (ตัวลวง prolonged labor เฉย ๆ, multiparity, congenital collagen weakness, constipation)"],
["พยุงหลัก = <b>levator ani</b> ที่ปิด genital hiatus + endopelvic fascia (uterosacral–cardinal)","ศีรษะผ่าน → puborectalis / pubococcygeus ถูกยืดจน<b>ฉีกจาก pubis (avulsion)</b> เสี่ยงสูงสุดกับ forceps","เบ่งนาน → กดและยืด <b>pudendal nerve</b> → กล้ามเนื้ออ่อนแรงซ้ำ","DeLancey: level I uterosacral–cardinal = apex · level II paravaginal = ผนังหน้า / หลัง · level III perineal body, perineal membrane","ผ่าคลอดเสี่ยงหย่อนน้อยกว่าคลอดทางช่องคลอด · อายุและขาด estrogen มาซ้ำเติมภายหลัง"],
["แยก <b>risk factor</b> (คลอดนาน, คลอดหลายครั้ง) กับ <b>mechanism</b> (กล้ามเนื้อ + เส้นประสาทเสีย) — โจทย์ถามอย่างหลัง"]),
S("pop-urinary-symptom","อาการปัสสาวะที่จำเพาะกับ POP",(2,),"SI125–126 ออกซ้ำหลาย rotation",
["อาการปัสสาวะที่ specifically related to prolapse → เปลี่ยนท่าหรือดันก้อนกลับจึงปัสสาวะออก (ตัวลวง hematuria, nocturia, ไข้ + ปวดหลัง, dysuria)"],
["ผนังหน้า / ยอดหย่อน → bladder ต่ำกว่าคอที่ยังถูกตรึง → <b>urethral kinking</b> → รอนาน สายอ่อน ไม่สุด","<b>Splinting</b>: ดันก้อนเพื่อปัสสาวะ (ผนังหน้า) หรือเพื่อถ่ายอุจจาระ (rectocele)","พบประวัตินี้ → POP-Q + postvoid residual (PVR)","อาการที่จำเพาะต่อ POP ที่สุดโดยรวม = เห็นหรือรู้สึกก้อนยื่น"],
["รุ่นพี่เคยเลือก urgency incontinence — พบร่วมได้แต่มาจาก detrusor ไม่จำเพาะ · SUI ก็ไม่ใช่ เพราะหย่อนมากขึ้นมักบัง SUI"]),
S("pop-risk-factor","ปัจจัยเสี่ยงของ POP",(9,37),"ถามแบบ NOT",
["NOT a risk factor → progesterone insufficiency / deficiency (ตัวลวง vaginal delivery, constipation, raised BMI, age)"],
["เสี่ยงจริง: <b>vaginal delivery (แรงที่สุด)</b>, forceps, อายุ, หมดระดู (<b>estrogen</b> ต่ำ), อ้วน, ท้องผูก / ไอเรื้อรัง, ยกของหนัก, โรค collagen, กรรมพันธุ์, เคยตัดมดลูก","Progesterone ไม่มีหลักฐานว่าเกี่ยว","กลไกสองทาง: <b>ตัวพยุงเสีย</b> (คลอด อายุ ขาด estrogen, collagen) + <b>แรงดันช่องท้องเพิ่มซ้ำ ๆ</b> (อ้วน ท้องผูก ไอ ยกของ)","ปัจจัยที่แก้ได้และควรแนะนำ: ลดน้ำหนัก รักษาท้องผูกและไอเรื้อรัง ฝึกขมิบหลังคลอด"],
["อ่านให้ชัดว่า <b>progesterone</b> ไม่ใช่ estrogen","บางรอบมีช้อย <b>ovarian cyst</b> พร้อมกัน และคีย์รุ่นพี่ตอบ ovarian cyst หรือทำเครื่องหมายทั้งคู่ — คลังตอบ progesterone เพราะก้อนใหญ่มากยังเพิ่มแรงดันช่องท้องได้"]),
S("rectocele-rv-exam","Rectovaginal exam ประเมิน rectocele",(40,),"มุมใหม่ของ SI134",
["ผนังหลังโป่งเมื่อเบ่ง ทำ rectovaginal exam ข้อใดถูก → rectocele can be confirmed by this examination (ตัวลวง ไม่ต้องปัสสาวะก่อน, ไม่ต้องเปลี่ยนถุงมือ, ไม่ต้องหล่อลื่น)"],
["ปัสสาวะก่อน → <b>เปลี่ยนถุงมือ</b> → หล่อลื่น → นิ้วชี้ใน vagina นิ้วกลางใน rectum → ให้เบ่ง","ผนังหน้าของ rectum โป่งเข้าช่องคลอด = <b>rectocele</b> · ลำไส้เลื่อนลงระหว่างสองนิ้ว = <b>enterocele</b>","คลำต่อ: RV septum, uterosacral ligament, cul-de-sac และ sphincter tone","ท้องผูกไม่ได้สัมพันธ์กับขนาด rectocele มากนัก ต้องหาสาเหตุอื่นของท้องผูกด้วย"],
["โครงสร้างแรกที่นิ้วผ่านคือหูรูดทวารหนัก ไม่ใช่ RV septum"]),
]
mx=[
S("pop-observation","POP ไม่มีอาการ: observation",(11,31,43),"check-up + stage 2 แล้วถาม management",
["60–66 ปี มาตรวจสุขภาพ POP-Q ต่ำสุด 0 (stage 2) → observation (ตัวลวง pessary, anterior colporrhaphy, vaginal hysterectomy, vaginal estrogen)","หมดระดู Aa 0 Ap 0 ไม่มีอาการ → observation"],
["<b>รักษาตามอาการ ไม่ใช่ตาม stage</b> (ACOG PB 214, 2019)","มักเริ่มรู้สึกก้อนเมื่อเลย hymen ออกมา","Observation = อธิบายโรค + PFMT + ลดน้ำหนัก + รักษาท้องผูก / ไอเรื้อรัง + นัดติดตาม","เปลี่ยนแผนเมื่อก้อนรบกวน ปัสสาวะไม่สุด เลือดออก / แผล หรือ hydronephrosis"],
["คีย์รุ่นพี่บางปีเลือก pessary — หาคำว่า check-up / ไม่มีอาการก่อน ถ้ามีก้อนถ่วงหรือปัสสาวะลำบากจึงเปลี่ยนเป็น pessary"]),
S("pessary-failure","เหตุที่ pessary ล้มเหลว",(10,24,38),"ให้ตาราง POP-Q มาแต่ไม่ได้ถาม stage",
["POP-Q gh 6 pb 3 TVL 7 ก้อนหน้า +2 → ทำไม pessary อาจล้มเหลว = wide genital hiatus","Stage 3 ปัจจัยที่ทำให้ใส่ไม่สำเร็จ → wide introitus (ตัวลวง severe prolapse, older age, postmenopause, anterior prolapse)","Pessary หลุดซ้ำ gh 5 → wide genital hiatus"],
["Pessary พิง pubic symphysis และ levator ani → ช่องเปิดกว้างไม่มีที่รับจึงหลุดเมื่อเบ่ง","ทำนายล้มเหลว: <b>gh กว้าง (ปกติราว 2–4 cm)</b>, <b>TVL สั้น ≤6–7 cm</b>, เคยตัดมดลูก / ผ่าตัด POP, posterior prolapse เด่น","Stage 3–4 <b>ไม่ใช่ข้อห้าม</b> ใช้แบบ space-filling (Gellhorn, donut, cube)","โดยรวมใส่สำเร็จราวสามในสี่"],
["คีย์รุ่นพี่บางปีตอบ anterior prolapse หรือ severe stage — ให้ดู <b>gh เทียบ TVL</b> ก่อน Ba","TVL 7 cm ในโจทย์ไม่ถือว่าสั้นเท่าช่องเปิด 6 cm ที่กว้าง"]),
S("pop-symptomatic-pessary","POP มีอาการ: pessary เป็นทางเลือกแรก",(22,34),"cervix โผล่พ้นช่องคลอดในผู้สูงอายุ",
["68 ปี cervix protruding → next = vaginal pessary (ตัวลวง TAH, oral estrogen, PFMT only, observation)","65 ปี ก้อนโผล่ + ปัสสาวะไม่พุ่ง cervix พ้นปากช่องคลอด → pessary insertion (ตัวลวง total hysterectomy, catheterization, excision, biopsy)"],
["ACOG PB 214: เสนอ pessary แก่ผู้มีอาการทุกรายที่ต้องการรักษา ก่อนหรือแทนการผ่าตัด","Ring = หย่อนไม่มาก ใส่ถอดเองได้ · Gellhorn / donut / cube = stage สูง","ดูแล: ถอดล้างสม่ำเสมอ ตรวจหาแผลกดทับ ให้ vaginal estrogen ถ้าเยื่อบุบาง · ตกขาว เลือดออก และแผลเป็นภาวะแทรกซ้อนที่พบ","PFMT ช่วยเฉพาะ stage ต้น"],
["<b>TAH อย่างเดียวไม่แก้ prolapse</b> เพราะปัญหาอยู่ที่เอ็นพยุง ถ้าผ่าต้องมี apical suspension","ช้อยมี vaginal hysterectomy และโจทย์ชี้ stage 4 มีอาการ → ดูเรื่องการผ่าตัด"]),
S("pop-surgery","POP stage 4 มีอาการ: ผ่าตัด",(15,),"ตัวเลขบอก stage 4 แล้วช้อยผ่าตัดมีแบบเดียว",
["Aa +3 Ba +6 C +8 TVL 9 + ปัสสาวะลำบาก → vaginal hysterectomy (ตัวลวง lifestyle, PFMT, vaginal estrogen, pessary)"],
["TVL−2 = 7 และ C +8 → <b>stage 4</b>","แข็งแรง มีบุตรพอ: <b>vaginal hysterectomy + apical suspension</b> (uterosacral หรือ sacrospinous) ± ซ่อมผนังหน้า / หลัง","เปิดหน้าท้อง / ส่องกล้อง: sacrocolpopexy","สูงอายุ ความเสี่ยงผ่าตัดสูง ไม่ต้องการมีเพศสัมพันธ์: <b>colpocleisis</b>","ก่อนผ่า: ตรวจ PVR และหา occult SUI ด้วย prolapse-reduction cough test"],
["Pessary ยังเป็นทางเลือกที่ต้องเสนอ ไม่ใช่ขั้นบังคับ — ปีที่ช้อยผ่าตัดเป็น TAH เปล่า ๆ ให้ตอบ pessary · ปีที่เป็น vaginal hysterectomy + stage 4 มีอาการให้ตอบผ่าตัด"]),
S("pop-decubitus-ulcer","Decubitus ulcer บนก้อนที่ยื่น",(35,48),"ข้อภาพ ช้อยชุดเดียวกันสองปี",
["Uterine / vault prolapse มีแผลคล้ายถลอกบนส่วนที่ยื่น → vaginal estrogen cream (ตัวลวง dicloxacillin, doxycycline, clotrimazole, triamcinolone)"],
["แผลจากการเสียดสี + เลือดดำคั่ง + เยื่อบุบาง ไม่ใช่การติดเชื้อ","<b>Estrogen cream + ดันก้อนกลับ</b> ด้วย pessary หรือ vaginal pack → หายแล้วจึงผ่าตัด","Estrogen ทำให้เยื่อบุหนาขึ้น เพิ่ม glycogen และเลือดเลี้ยง แผลจึงปิด","ไม่หายหรือขอบแข็ง → biopsy แยกมะเร็ง"],
["เห็นแดงแล้วเลือก antibiotic / steroid — steroid ยิ่งทำให้เยื่อบุบาง"]),
]
ui=[
S("vaginal-estrogen-oab","Vaginal estrogen กับปัสสาวะเล็ด",(3,20,30),"คู่ลวงคือ treatment กับ prevention และ urgency กับ stress",
["Local estrogen มีประโยชน์กับภาวะใด → treatment of urgency incontinence / OAB (ตัวลวง รักษา SUI เดี่ยว ๆ, ป้องกัน SUI, ป้องกัน UUI, ทุกชนิด)","ภาวะที่แนะนำ local มากกว่า systemic → urgency incontinence / OAB (ตัวลวง hot flushes, night sweats, osteoporosis)","Vaginal estrogen ช่วยปัสสาวะเล็ดอย่างไร → it treats urgency incontinence"],
["Urethra, trigone, ช่องคลอดมี estrogen receptor → เยื่อบุหนาขึ้น ลด <b>urgency, frequency, recurrent UTI</b>","SUI = การพยุง urethra / sphincter เสีย → estrogen เดี่ยวไม่พอ","<b>Systemic (oral) estrogen ทำให้ปัสสาวะเล็ดมากขึ้น</b> (WHI)","ใช้เสริม bladder training และยา OAB ไม่ใช่แทน"],
["มีหลักฐานเรื่อง<b>รักษา</b> ไม่มีเรื่อง<b>ป้องกัน</b>","คีย์รุ่นพี่บางปีตอบ ‘ไม่ช่วย’ หรือ ‘prevents and treats both’ — ถูกแค่บางส่วน ให้เลือกช้อย treatment of urgency"]),
S("occult-sui","Occult (masked) stress urinary incontinence",(5,36),"เล็ดแล้วหยุดเมื่อก้อนหย่อนมากขึ้น",
["เคยไอเล็ด พอ prolapse แย่ลงกลับหยุดเล็ด → occult SUI (ตัวลวง cure of SUI, overflow, urge, VVF)","มวลยื่นมากขึ้นแล้วอาการเล็ดหายไป → occult SUI"],
["หย่อนมาก → <b>urethral kinking</b> บัง SUI ที่ยังมีอยู่","ตรวจ: bladder เต็ม → <b>ดันก้อนกลับ</b> (pessary, speculum, swab) → ให้ไอ → เล็ด = บวก","สำคัญเพราะหลังซ่อม prolapse อาจกลับมาเล็ด → คุยเรื่องทำ midurethral sling พร้อมกัน (ACOG PB 214)","ตัดช้อย: VVF ไหลตลอดเวลา · urge มาพร้อมปวดเร่ง · overflow ต้อง PVR สูง"],
["อาการหายไม่ได้แปลว่าโรคหาย — กลไกถูกบัง ไม่ได้ถูกแก้","คำที่ถูกคือ urethral kinking ไม่ใช่ ureteral"]),
S("incontinence-pessary","Pessary สำหรับ SUI",(7,42),"จำคำว่า knob",
["Pessary ที่เหมาะกับ stress urinary incontinence → ring with knob (ตัวลวง Shaatz, cube, Gellhorn, donut, ring without support)"],
["<b>Knob</b> วางหลัง pubic symphysis ดัน urethrovesical junction ตอนไอ","Support: ring, Shaatz = หย่อนน้อย–ปานกลาง · Space-filling: Gellhorn, donut, cube = หย่อนมาก","SUI first line: <b>PFMT ≥3 เดือน</b> + ลดน้ำหนัก · ผ่าตัดหลัก = midurethral sling","เหมาะกับคนที่เล็ดเฉพาะบางกิจกรรม หรือยังไม่อยาก / ไม่พร้อมผ่าตัด"],
["แน่นกว่าไม่ได้แปลว่ากันเล็ดได้ · ดันก้อนกลับด้วย pessary ธรรมดาอาจทำให้ occult SUI ปรากฏ"]),
S("mixed-incontinence","Mixed urinary incontinence",(28,32,44),"จามเล็ด + ปวดเร่ง ออกติดกันสามปี",
["เล็ดเมื่อจาม / ไอ + ปวดทันทีต้องรีบเข้าห้องน้ำ → mixed urinary incontinence (ตัวลวง SUI, UUI, overflow, VVF)"],
["<b>SUI</b> = เล็ดตอนไอ จาม ออกแรง · <b>UUI</b> = เล็ดพร้อม urgency · <b>MUI</b> = ทั้งสอง","ตรวจพื้นฐานทุกราย: UA, <b>PVR</b>, cough stress test, bladder diary, ตรวจ POP","รักษาอาการที่รบกวนมากกว่าก่อน เริ่มด้วย PFMT + bladder training","กลไก: SUI = urethral hypermobility / intrinsic sphincter deficiency · UUI = detrusor overactivity"],
["คีย์รุ่นพี่บางฉบับหยุดที่ SUI — อ่านท่อนหลังให้จบ","นิยามเคร่งครัดต้องเล็ดพร้อม urgency ด้วย ถ้าปวดเร่งแต่ไม่เคยเล็ดจากปวด = SUI + OAB dry แต่ในช้อยที่มีให้ตอบ MUI"]),
S("oab-vs-cystitis","OAB (dry) กับ acute cystitis",(27,29),"ตัวตัดสินคือเล็ดไหม และแสบขัดไหม",
["Urgency + frequency แต่ never leaked → overactive bladder (dry)","30 ปี ปวดเหนือหัวหน่าว 1 สัปดาห์ + dysuria + urgency + frequency กลั้นได้ → acute cystitis (ตัวลวง interstitial cystitis, OAB, UUI)"],
["<b>OAB</b> = urgency ± frequency, nocturia โดยไม่มี UTI หรือโรคอื่น · ไม่เล็ด = dry · เล็ด = wet (UUI)","วินิจฉัยจากอาการ ไม่ต้องทำ urodynamics ก่อนเริ่มรักษา แต่ต้อง UA ก่อน","<b>Dysuria + เริ่มเฉียบพลัน</b> = cystitis · E. coli ราว 75–95%","Interstitial cystitis / BPS = ปวดเรื้อรังเกิน 6 สัปดาห์ ปวดมากตอน bladder เต็ม ไม่มีเชื้อ"],
["รุ่นพี่เคยวง UUI ในรายที่ไม่เคยเล็ด — ไม่มีการเล็ดใช้คำว่า incontinence ไม่ได้"]),
S("urgency-conservative","รักษา urgency incontinence ขั้นแรก",(13,),"ถามแบบ EXCEPT",
["P4 frequency + urgency incontinence มดลูกปกติ UA ปกติ → ทุกข้อเหมาะ EXCEPT vaginal pessary (ตัวลวง เลี่ยงอาหารเผ็ด / เปรี้ยว, PFMT, จำกัดน้ำที่มากเกิน, bladder training)"],
["ขั้น 1: <b>bladder training</b> (ยืดเวลาทีละ 15–30 นาที), PFMT, จำกัดน้ำพอดี, เลี่ยง caffeine แอลกอฮอล์ ของเผ็ดเปรี้ยว, ลดน้ำหนัก","ขั้น 2: β3-agonist (mirabegron, vibegron) หรือ antimuscarinic","ขั้น 3: onabotulinumtoxinA, sacral neuromodulation, PTNS","Pessary ใช้กับ POP และ SUI ไม่ใช่ urgency ล้วน"],
["คีย์รุ่นพี่ลังเลกับช้อยอาหารเพราะคิดว่า P4 มี prolapse — โจทย์ไม่มีก้อนหรือ POP-Q ถ้าต้นฉบับมี prolapse ร่วม คำตอบอาจเปลี่ยน"]),
S("anticholinergic-side-effect","ผลข้างเคียงยา OAB กลุ่ม anticholinergic",(18,),"ใช้กลไกตัดช้อย",
["Common side effect ของ anticholinergic → constipation (ตัวลวง diarrhea, increased frequency, nausea, migraine)"],
["Oxybutynin, tolterodine, solifenacin ปิด M3 → <b>ปากแห้ง (บ่อยสุด)</b>, <b>ท้องผูก</b>, ตามัว, ปัสสาวะค้าง","ห้าม / ระวัง: narrow-angle glaucoma, urinary retention, gastric retention","ผู้สูงอายุ: สับสน และสัมพันธ์กับความจำเสื่อม → พิจารณา β3-agonist ก่อน","ก่อนให้ยาตรวจ PVR โดยเฉพาะผู้สูงอายุหรือมีอาการปัสสาวะไม่สุด"],
["มีทั้ง dry mouth และ constipation ให้เลือก dry mouth","ท้องเสีย ปัสสาวะบ่อย = ฝั่งกระตุ้น cholinergic"]),
S("atrophy-vaginal-estrogen","Atrophic vaginitis: vaginal estrogen",(50,),"ข้อเดียวกับหมวด Vulva & vagina",
["หมดระดู แสบ คัน dyspareunia → vaginal estrogen (ตัวลวง KY jelly only before intercourse, steroid cream, oral progestin, antifungal)"],
["อาการน้อย = moisturizer / lubricant · หลายอาการหรือรบกวน = <b>low-dose vaginal estrogen</b> (estriol หรือ estradiol ได้ทั้งคู่)","ขนาดต่ำทางช่องคลอดไม่ต้องเติม progestogen","กลไก: เยื่อบุหนาขึ้น glycogen และ lactobacilli กลับมา pH ลดลง","รูปแบบครีม เม็ดสอด และวงแหวนได้ผลใกล้เคียงกัน เลือกตามความสะดวก"],
["KY หล่อลื่นชั่วคราว ไม่ทำให้เยื่อบุกลับมาหนา"]),
]
ret=[S("urinary-retention","Urinary retention / overflow",(8,12,23,39),"PVR 450 mL หรือก้อนหายหลังใส่ Foley คือคำใบ้",
["Cystic midline pelvic mass หายหลังใส่ Foley → urinary retention (ตัวลวง ovarian cyst, urachal cyst, pelvic kidney, cystocele)","ไหลเอง + ไอเล็ด + <b>PVR 450 mL</b> → urinary retention (ตัวลวง mixed incontinence, OAB)","ปวดท้องน้อย + จามแล้วเล็ด + PVR 450 → urinary retention","62 ปี acute retention ระบายปัสสาวะแล้ว → next step = pelvic examination (ตัวลวง US, uroflowmetry, CBC, X-ray)"],
["PVR ปกติ &lt;50–100 mL · <b>&gt;150–200 mL ผิดปกติ</b>","Bladder ล้น → overflow: ไหลเองและเล็ดเมื่อแรงดันเพิ่ม เลียนแบบ SUI / MUI","สาเหตุ: detrusor underactivity (DM, sacral lesion, anticholinergic, opioid) หรือ obstruction (POP, myoma, หลัง sling, อุจจาระอุดตัน), herpes","ลำดับ: <b>ระบายปัสสาวะ → ตรวจภายใน (POP, ก้อน) → UA → ภาพ / urodynamics</b>","ก้อนกลางท้องน้อยทุกราย ให้สวนปัสสาวะหรือให้ปัสสาวะก่อนประเมินซ้ำ"],
["รุ่นพี่บางปีตอบ mixed — <b>ดู PVR ก่อนตั้งชื่อชนิด</b>; PVR สูงแล้วให้ anticholinergic จะยิ่งค้าง","ชื่อตรงที่สุดคือ overflow incontinence ถ้ามีในช้อยพร้อม PVR สูงให้พิจารณา แต่ชุดที่ออกมีแค่ urinary retention"])]
fis=[
S("fistula-most-common","Urogenital fistula ที่พบบ่อยที่สุด",(4,47),"ความรู้ตรงตัว ออกแทบทุกปี",
["Most common urogenital fistula (developed settings / หลังผ่าตัดนรีเวช) → vesicovaginal fistula (ตัวลวง ureterovaginal, urethrovaginal, vesicouterine, rectovaginal)"],
["<b>VVF</b> พบบ่อยที่สุดทั้งในประเทศรายได้สูงและต่ำ","ประเทศรายได้สูง: หลัง <b>hysterectomy</b> จากโรคไม่ร้าย · รายได้ต่ำ: obstructed labor","Bladder base ติด cervix และ upper vagina จึงบาดเจ็บตอนเลาะหรือเย็บ cuff","อื่น ๆ: รังสี มะเร็ง"],
["Ureter เสี่ยงบาดเจ็บจริงแต่น้อยกว่า bladder · rectovaginal, enterovaginal, colovaginal ไม่ใช่ urogenital fistula"]),
S("vvf-diagnosis","น้ำรั่วทางช่องคลอดหลังตัดมดลูก: VVF",(14,25),"ดูชนิดน้ำและความต่อเนื่อง",
["2 เดือนหลัง hysterectomy น้ำไหลทางช่องคลอดตลอดเวลา → VVF (ตัวลวง SUI, UUI, cuff infection)","Vaginal hysterectomy + third-degree laceration วันที่ 7 น้ำใสรั่ว → VVF (ตัวลวง rectovaginal fistula, ureteric thermal injury)"],
["ไหล<b>ต่อเนื่อง</b>ทั้งวันทั้งคืน ไม่เจ็บ เริ่มราว 1–6 สัปดาห์ (มัก 7–14 วัน) หลังผ่าตัด","พิสูจน์ว่าเป็นปัสสาวะ: creatinine ในน้ำสูงกว่าใน serum มาก","ยืนยัน: dye / three-swab test, cystoscopy + <b>CT urography หา ureteric injury ร่วม</b>","รักษา: รูเล็กพบเร็วลองใส่สายสวนคาไว้ · ไม่ปิดจึงผ่าตัดซ่อมเมื่อเนื้อเยื่อหายอักเสบ"],
["Third-degree laceration หลอกให้ตอบ rectovaginal fistula: น้ำใส = ปัสสาวะ · ลม / อุจจาระ = ลำไส้ · หนอง = ติดเชื้อ"]),
S("fistula-dye-test","ตรวจแรกเมื่อสงสัย fistula: dye test",(33,46),"SI133–134 ช้อยชุดเดียวกัน",
["1 สัปดาห์หลังผ่าตัด / total hysterectomy ปัสสาวะรั่วทางช่องคลอดต่อเนื่อง → initial investigation = dye test (ตัวลวง IVP, UA, urine culture, MRI, urodynamics)"],
["ใส่ <b>methylene blue ผ่านสายสวนเข้า bladder</b> + วางสำลี / tampon ในช่องคลอด","เปื้อน<b>ฟ้า</b> = VVF · เปียกแต่ไม่ฟ้า = สงสัย <b>ureterovaginal</b> · กิน phenazopyridine แล้วเปื้อน<b>ส้ม</b> = จาก ureter","ต่อด้วย cystoscopy และ CT urography / retrograde pyelography","เวลาที่เข้ากัน: เนื้อขาดเลือดหลุดราววันที่ 5–14 หลังผ่าตัด"],
["บันทึกที่ว่าให้ methylene blue ทางหลอดเลือดดำไม่ใช่การทดสอบ VVF ที่ใช้ทั่วไป","มี<b>ปวดท้อง + เพิ่งผ่า laparoscopy 2 วัน</b> → เปลี่ยนคำตอบเป็น IVP / CT urography"]),
S("ureteric-injury","Ureteric injury หลัง laparoscopy",(16,),"คู่เทียบของ dye test",
["2 วันหลัง laparoscopic operation น้ำใสรั่วทางช่องคลอด + ปวดท้อง → IVP (หรือ CT urography) (ตัวลวง UA/UC, cystoscopy, observation, hemoculture)"],
["เร็ว + <b>ปวดท้อง</b> = ปัสสาวะรั่วในช่องท้อง (urinoma) จาก ureter ถูกตัด หนีบ หรือไหม้","จุดเสี่ยง: ใต้ uterine artery, ที่ IP ligament / pelvic brim, ใกล้ uterosacral","<b>CT urography</b> เป็นมาตรฐานปัจจุบัน (IVP เมื่อไม่มี) → retrograde study + ใส่ ureteral stent หรือผ่าตัดซ่อม / reimplantation","Serum creatinine สูงขึ้นได้จากการดูดซึมกลับ"],
["รุ่นพี่ปีหนึ่งเลือก UA/UC — ไม่บอกตำแหน่งรั่วและไม่ใช่ fluid creatinine","Cystoscopy เห็นแต่ bladder ไม่เห็นทั้ง ureter"]),
]
o=dict(tag=TAG,title=TAG,intro="<ul><li>แกนของหมวด: <b>อ่าน POP-Q</b>, <b>เลือกรักษา POP ตามอาการ</b>, <b>แยกชนิดปัสสาวะเล็ด</b> และ <b>fistula หลังผ่าตัด</b></li><li>ข้อที่ออกซ้ำมากที่สุดคือกลไก POP หลังคลอด (levator ani tear + pudendal nerve injury) รองลงมาคือ splinting, vaginal estrogen กับ urgency, VVF และ occult SUI</li><li>ก่อนตอบให้ดูตัวเลขก่อนเสมอ: <b>จุดต่ำสุดกับ TVL−2</b>, <b>gh</b> เมื่อถามเรื่อง pessary, <b>PVR</b> เมื่อถามชนิดปัสสาวะเล็ด</li><li>ไม่มีอาการ = observe · มีอาการ = pessary หรือผ่าตัดที่แก้ apex · TAH เปล่า ๆ ไม่ใช่การรักษา POP</li></ul>",
groups=fin([dict(title="POP: กลไก อาการ และ POP-Q",sections=pop),dict(title="POP: การรักษา",sections=mx),dict(title="ปัสสาวะเล็ดและ OAB",sections=ui),dict(title="ปัสสาวะค้าง",sections=ret),dict(title="Fistula และ ureteric injury",sections=fis)]))
out("pelvic-floor",esc(o))
