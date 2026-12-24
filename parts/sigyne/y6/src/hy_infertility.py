# High-yield MCQ · Infertility · รันจาก repo root: python3 parts/sigyne/y6/src/hy_infertility.py
import sys,os,re
sys.path.insert(0,os.path.abspath(os.path.dirname(__file__)+'/..'))
from hylib import groups,out
GR=groups("Infertility")
def G(*n):
    r=[]
    for i in n:
        for k in GR[i]:
            if k not in r: r.append(k)
    return r
def fx(x):
    if isinstance(x,str): return re.sub(r'<(?=[\s\d])','&lt;',x)
    if isinstance(x,list): return [fx(i) for i in x]
    if isinstance(x,dict): return {k:(v if k=='members' else fx(v)) for k,v in x.items()}
    return x
rot=lambda ks:len({k.rsplit('|',1)[0] for k in ks})
def S(id,title,trend,asked,pattern,pearls,mem): return dict(id=id,title=title,trend=trend,asked=asked,pattern=pattern,pearls=pearls,members=G(*mem))
semen=dict(title="Male factor & semen analysis",sections=[
S("sa-terms","คำเรียกผล semen ผิดปกติ",
 "ถามนิยามตรง ๆ ซ้ำหลายปี",
 ["absence of sperm in the semen → azoospermia","abnormal / poor sperm motility → asthenozoospermia"],
 ["<b>Azoospermia</b> = มีน้ำเชื้อแต่ไม่มีตัวอสุจิ (ปั่นตะกอนส่องซ้ำ ตรวจอย่างน้อย 2 ครั้ง) · <b>Aspermia</b> = ไม่มีน้ำเชื้อเลย",
  "<b>Asthenozoospermia</b> = motility ต่ำ (progressive < 30% หรือ total < 42%) · <b>Oligozoospermia</b> = จำนวนน้อย (< 16 ล้าน/mL) · <b>Teratozoospermia</b> = รูปร่างปกติ < 4% · Necrozoospermia = อสุจิตาย",
  "Azoospermia: <b>FSH ปกติ + อัณฑะขนาดปกติ</b> = obstructive (vasectomy, CBAVD → ตรวจ CFTR) · <b>FSH สูง + อัณฑะเล็ก</b> = non-obstructive (karyotype 47,XXY, Y microdeletion)",
  "Hypogonadotropic hypogonadism รักษาด้วย gonadotropin ได้"],
 ["มีคำว่า <b>zoo</b> = พูดถึงตัวอสุจิ; -spermia เฉย ๆ = พูดถึงน้ำเชื้อ",
  "ไม่ขยับไม่เท่ากับตาย → ต้องทำ vitality test ก่อนเรียก necrozoospermia"],[2,4,34]),
S("sa-params","Semen analysis: วัดอะไรได้ / ไม่ได้",
 "",
 ["ข้อใด NOT assessed ใน routine semen analysis → sperm fertilizing capacity","routine SA บอกอะไรไม่ได้ → sperm fertilizing ability"],
 ["วัดได้: volume, pH, liquefaction, viscosity, concentration, motility, morphology, vitality, WBC",
  "<b>วัดไม่ได้: fertilizing capacity</b> — รู้จริงจากผลปฏิสนธิใน IVF",
  "ผลปกติยังปฏิสนธิล้มเหลวได้; ค่าต่ำกว่าเกณฑ์ไม่ได้แปลว่าเป็นหมัน",
  "ผิดปกติ → ตรวจซ้ำห่างราว 1–3 เดือน (spermatogenesis ราว 74 วัน)",
  "ฝ่ายชายเกี่ยวข้องราวครึ่งหนึ่งของคู่มีบุตรยาก → ตรวจพร้อมฝ่ายหญิงตั้งแต่แรก"],
 ["pH และ viscosity ไม่เกี่ยวกับตัวอสุจิแต่อยู่ในรายงานมาตรฐาน WHO จึงไม่ใช่คำตอบ"],[1,30]),
S("sa-values","ค่าอ้างอิง WHO 2010 vs 2021",
 "",
 ["WHO 2010 lower limit ของ sperm concentration → 15 million/mL","ค่าใดปกติตาม WHO 2021 → semen volume 2.0 mL"],
 ["<b>WHO 2021</b> (RTCOG GY 65-023 ใช้): volume ≥ 1.4 mL · concentration ≥ 16 ล้าน/mL · total motility ≥ 42% · progressive ≥ 30% · morphology ≥ 4%; เพิ่ม total number ≥ 39 ล้าน · vitality ≥ 54% · pH ≥ 7.2",
  "<b>WHO 2010</b>: 1.5 mL · <b>15 ล้าน/mL</b> · 39 ล้าน · total 40% · progressive 32% · 4% · vitality 58%",
  "WHO 1999: concentration 20 ล้าน/mL",
  "ค่าเหล่านี้คือ 5th percentile ของชายที่คู่ตั้งครรภ์ใน 12 เดือน"],
 ["ดูปีของ WHO ในโจทย์ก่อน: 1999 = 20, 2010 = 15, 2021 = 16 ล้าน/mL; ไม่บอกปีให้ใช้ 2021",
  "30% เป็นเกณฑ์ progressive ไม่ใช่ total motility"],[6,22]),
S("sa-collect","การเก็บน้ำเชื้อ",
 "",
 ["ข้อใดถูกเรื่อง semen analysis → งดหลั่ง 4–7 วัน","ข้อใดถูกเรื่อง semen collection → งดหลั่ง 3–5 วัน (ตัวลวง liquefaction 1–2 ชม., ส่ง lab ใน 3 ชม., ถุงยางธรรมดา, incubator 37 °C)"],
 ["งดหลั่ง <b>2–7 วัน</b> — ช่วงแคบที่อยู่ในกรอบ (3–5, 4–7 วัน) ถือว่าถูก",
  "<b>1 ชั่วโมง</b> ใช้ทั้งสองเรื่อง: ส่งถึง lab ภายใน 1 ชม. และ liquefaction เสร็จภายใน 1 ชม.",
  "Masturbation ลงภาชนะปากกว้างสะอาด เก็บทุกหยด (ส่วนแรกอสุจิมากสุด); ถุงยางทั่วไปมีสารเป็นพิษต่ออสุจิ",
  "เก็บที่ 20–37 °C ระหว่างส่ง ไม่ต้องใช้ incubator"],
 ["งดสั้นไป → จำนวนต่ำ; งดนานไป → motility ลด"],[10,24]),
S("male-anatomy","กายวิภาคฝ่ายชาย: สร้าง เก็บ และน้ำเชื้อมาจากไหน",
 "",
 ["Spermatogenesis เกิดที่ไหน → seminiferous tubules","ตำแหน่งใด NOT contain sperm → seminal vesicle","ต่อมใดให้ seminal fluid มากที่สุด → seminal vesicles"],
 ["ทางเดิน: <b>seminiferous tubule (สร้าง) → rete testis → epididymis (สุก / เก็บ) → vas deferens → ejaculatory duct → urethra</b>",
  "<b>Seminal vesicle</b> 60–70% ของปริมาตร: ด่าง, fructose, prostaglandin — เป็นต่อม<b>ไม่ใช่ที่เก็บอสุจิ</b>",
  "Prostate 20–30%: กรด, PSA ละลายลิ่ม; อัณฑะ + epididymis < 5%",
  "FSH → Sertoli cell; LH → Leydig cell (testosterone); ใช้เวลาราว 64–74 วัน"],
 ["น้ำเชื้อน้อย + เป็นกรด + ไม่มีอสุจิ → ejaculatory duct obstruction / CBAVD","อย่าสลับที่สร้าง (tubule) กับที่สุก (epididymis)"],[11,19,37]),
])
cause=dict(title="นิยามและสาเหตุ",sections=[
S("history-cause","อ่านประวัติหาสาเหตุ และ fertile window",
 "โจทย์ combination ชุดเดียวกันวนกลับมาตั้งแต่ SI130 ถึง SI134",
 ["(a) ระดูมาวันที่ 15, 11, 7, 4 (b) ร่วมเพศเฉพาะวันตกไข่ (c) ectopic ตัดท่อสองข้าง (d) PCOS กิน progestin 10 วัน/เดือน ระดูมาปกติ (e) subserous myoma → c + d",
  "คู่ประวัติที่ชี้สาเหตุ infertility ที่สุด → PCOS on progestin + bilateral salpingectomy",
  "ข้อใด NOT required ในการตั้งครรภ์ธรรมชาติ → ร่วมเพศภายใน 2–3 วัน<b>หลัง</b>ตกไข่"],
 ["วันที่เลื่อนแต่ช่วงห่าง 24–38 วันสม่ำเสมอ = <b>รอบปกติ ไข่ตก</b> (รอบ 33 วันตกไข่ราววันที่ 19)",
  "<b>Withdrawal bleeding</b> จาก progestin ไม่ใช่หลักฐานไข่ตก → PCOS ยัง anovulation",
  "ตัดท่อสองข้าง = absolute tubal factor → IVF",
  "<b>Fertile window = 5 วันก่อนถึงวันตกไข่</b>: อสุจิอยู่ได้ 3–5 วัน ไข่อยู่ได้ 12–24 ชม.; ดีที่สุดร่วมเพศทุก 1–2 วันช่วงนี้",
  "Subserous myoma ไม่ดันโพรงมดลูก → ไม่ทำให้มีบุตรยาก",
  "ตั้งครรภ์ธรรมชาติต้องมี: ไข่ที่ดี, อสุจิปฏิสนธิได้, ท่อเปิด ≥ 1 ข้าง, โพรงมดลูกปกติ"],
 ["ร่วมเพศ<b>เฉพาะ</b>วันตกไข่ยังท้องได้ จึงไม่ใช่สาเหตุ; ร่วมเพศ<b>หลัง</b>ตกไข่ 2–3 วันแทบไม่มีโอกาส — ดูคำว่าก่อน / หลัง"],[15,28,35,36,42]),
S("common-cause","สาเหตุฝ่ายหญิงที่พบบ่อยที่สุด",
 "คำตอบขึ้นกับว่ามี anovulation ในช้อยหรือไม่",
 ["most common female factor → chronic anovulation","ช้อยไม่มี anovulation → fallopian tube obstruction","PCOS มีบุตรยากจากอะไรเป็นหลัก → chronic anovulation (ตัวลวง oligomenorrhea, metabolic syndrome)"],
 ["ลำดับตามตำรา: <b>ovulatory > tubal / peritoneal > endometriosis > uterine > cervical</b> (สองกลุ่มแรกราว 20–40% แล้วแต่พื้นที่)",
  "WHO I: FSH, E2 ต่ำ (เครียด ผอม ออกกำลังหนัก) → แก้สาเหตุ / gonadotropin",
  "<b>WHO II: FSH ปกติ ราว 85% เกือบทั้งหมด PCOS → letrozole เป็นทางเลือกแรก</b> (RTCOG GY 65-023, International PCOS Guideline 2023)",
  "WHO III: FSH สูง (POI) → donor oocyte",
  "ตรวจเพิ่ม: prolactin (cabergoline), TSH"],
 ["SI126 ตอบ tubal obstruction เพราะไม่มี chronic anovulation ในช้อย — hyperprolactinemia เป็นแค่สาเหตุย่อย",
  "Oligomenorrhea เป็น<b>ผล</b>ของไข่ไม่ตก ไม่ใช่สาเหตุ"],[17,18,31,40]),
S("definition","นิยาม infertility",
 "",
 ["คู่ใดเข้านิยาม infertility → มีลูก 4 ขวบ ไม่คุมกำเนิด 3 ปี ร่วมเพศ 4 ครั้ง/สัปดาห์","ตัวลวง: แต่งงาน 4 ปี เพิ่งหยุด COC 6 เดือน; แต่งงาน 8 เดือน; ร่วมเพศไม่สม่ำเสมอ"],
 ["<b>≥ 12 เดือน</b> ร่วมเพศสม่ำเสมอ<b>โดยไม่คุมกำเนิด</b> (คู่ปกติท้องราว 85% ใน 1 ปี)",
  "RTCOG GY 65-023: อายุหญิง <b>≥ 35 ปี ตรวจที่ 6 เดือน · ≥ 40 ปี ส่งต่อทันที</b>",
  "นับจากวันหยุดคุมกำเนิด ไม่ใช่วันแต่งงาน",
  "Primary = ไม่เคยท้อง · <b>secondary = เคยท้อง</b> (รวมแท้ง / ectopic)"],
 ["มีลูกแล้วไม่ตัดการวินิจฉัย","หญิง 39 ปี แต่งงาน 8 เดือน: ถึงเกณฑ์<b>เริ่มตรวจ</b>แล้ว แต่คู่ที่เข้านิยามชัดกว่าคือรายที่เกิน 12 เดือน"],[7,41]),
S("tubal-pid","PID → tubal factor",
 "",
 ["Primary infertility รอบปกติ เป็น PID 2 ครั้งใน 3 เดือน → tubal factor","ไม่เคยตั้งครรภ์ + PID สองครั้ง ปัญหาอยู่ที่ใด → tubal factor (ตัวลวง pelvic factor, peritoneal factor)"],
 ["Chlamydia / gonorrhea ทำลาย cilia → พังผืด, fimbria ติด, hydrosalpinx",
  "<b>Tubal infertility หลัง PID: ราว 10% → 20% → ≥ 40%</b> หลัง 1, 2, 3 ครั้ง",
  "จับคู่ประวัติ: รอบผิดปกติ = ovulatory · PID / ผ่าตัดเชิงกราน = tubal · ปวดระดูรุนแรง = peritoneal (endometriosis)",
  "ตรวจ HSG (ไม่ทำขณะติดเชื้อ) → ท่อตันสองข้าง = IVF; hydrosalpinx ตัด / ปิดท่อก่อน IVF"],
 ["Mild dysmenorrhea หายด้วยยาแก้ปวดเป็นตัวลวงให้คิด endometriosis"],[27,33]),
])
inv=dict(title="การตรวจ",sections=[
S("hsg","ตรวจท่อนำไข่: HSG หรือ laparoscopy",
 "",
 ["ไม่ท้อง 5 ปี semen ปกติ รอบปกติ → next = hysterosalpingography (ตัวลวง TVS, postcoital test, SIS)","คู่แต่งงาน 5 ปี PV ปกติ semen ปกติ → HSG","ระดูปกติ PV + TVS + semen ปกติ (ช้อยไม่มี HSG) → laparoscopy"],
 ["พื้นฐาน (RTCOG GY 65-023): <b>semen analysis, TVS, HSG, ovulation</b>; <b>laparoscopy + chromopertubation = ขั้นถัดไป</b>",
  "คิดเป็นด่าน: อสุจิ → ไข่ตก → <b>ท่อ</b> → โพรงมดลูก; ด่านไหนยังไม่ตรวจให้ตรวจด่านนั้น",
  "HSG หลังหมดระดูก่อนตกไข่ (ราววันที่ 6–11) เห็นโพรงมดลูก + spillage; proximal block อาจเป็น spasm",
  "Laparoscopy เห็น endometriosis / พังผืดและรักษาได้ในครั้งเดียว — เลือกเมื่อ HSG ผิดปกติหรือสงสัย endometriosis",
  "Postcoital test และ endometrial biopsy ไม่ทำเป็น routine แล้ว"],
 ["TVS ไม่บอกว่าท่อเปิด",
  "มี HSG ในช้อย → HSG; ไม่มี HSG และยังไม่เคยดูท่อ → laparoscopy (SI127) อย่าเพิ่งเรียก unexplained แล้วกระโดดไป IUI / IVF"],[5,20,39]),
S("ovarian-reserve","Ovarian reserve test",
 "",
 ["Test ใด NOT used ประเมิน ovarian reserve → inhibin A","NOT an ovarian reserve test → inhibin A with estradiol","ใช้ประเมินไม่ได้ → inhibin, E2 (ตัวลวง FSH, CCCT, AMH, AFC)"],
 ["ใช้ได้: <b>AMH</b> (ตรวจวันไหนก็ได้), <b>AFC</b> (follicle 2–10 mm ต้นรอบ), <b>FSH วันที่ 2–4 + E2</b>, <b>inhibin B</b>, CCCT (เก่า แต่ยังนับ)",
  "<b>Inhibin A</b> = corpus luteum / รก สูงช่วง luteal → ไม่ใช่ reserve test",
  "AMH + AFC ดีที่สุดในการทำนายจำนวนไข่ที่ได้จากการกระตุ้น; COC ทำให้ AMH ต่ำชั่วคราว; PCOS AMH สูง",
  "บอก<b>ปริมาณ</b> ไม่บอกคุณภาพไข่ (คุณภาพขึ้นกับอายุ) และไม่ใช้คัดกรองคนที่ยังไม่พยายามมีบุตร"],
 ["Müllerian inhibiting substance = AMH ชื่อเดียวกัน","E2 เดี่ยว ๆ ไม่ใช่ reserve test ใช้ช่วยแปล FSH เท่านั้น"],[12,23,29]),
])
tx=dict(title="การรักษาและ ART",sections=[
S("endometriosis-infertility","มีบุตรยาก + endometriosis → ผ่าตัด ไม่ใช่ฮอร์โมน",
 "",
 ["32 ปี ไม่ท้อง 2 ปี endometrioma 5 cm ปวด semen ปกติ → laparoscopic ovarian cystectomy","30 ปี ไม่ท้อง 2 ปี severe progressive dysmenorrhea → laparoscopy","infertile 3 ปี TVS พบ endometriotic cyst → surgery","27 ปี ไม่ท้อง 12 เดือน ก้อนติดแน่น 6 cm ยังไม่มีภาพ → TVS"],
 ["<b>อยากท้อง = ห้ามกดไข่ตก</b>: COC, progestin, GnRH ไม่เพิ่มโอกาสตั้งครรภ์ (ESHRE 2022)",
  "Laparoscopy: วินิจฉัย + ตัด / จี้รอยโรค + เลาะพังผืด + chromopertubation; minimal–mild disease ทำแล้วตั้งครรภ์เพิ่มขึ้น",
  "Endometrioma มีอาการ → cystectomy ดีกว่า drainage / ablation; ระวัง AMH ลด",
  "ก่อน IVF <b>ไม่ผ่า endometrioma เป็น routine</b> (ไม่เพิ่ม live birth) ยกเว้นปวด สงสัยมะเร็ง หรือขวางการเก็บไข่",
  "หลังผ่า ลองเอง 6–12 เดือน → IVF; อายุมาก / AMH ต่ำ / เป็นซ้ำ → พิจารณา ART ก่อน"],
 ["ลำดับ: คลำก้อนได้แต่ยังไม่มีภาพ → TVS ก่อน; มีผล TVS แล้ว → surgery",
  "เคสไม่มีก้อนแต่ปวดมาก (SI130) คำตอบ laparoscopy ไม่ใช่ IUI / IVF"],[9,13,14,16]),
S("art-definition","ART / fertility treatment คืออะไร",
 "",
 ["NOT a fertility treatment → adoption","NOT an assisted reproductive technology → adoption (ตัวลวง sperm / oocyte / embryo donation, gestational surrogacy)"],
 ["ถามตัวเองว่าวิธีนั้นจบที่ ‘การตั้งครรภ์จากหัตถการ’ ไหม — <b>adoption ไม่ใช่</b>",
  "ART = จัดการไข่ / ตัวอ่อนนอกร่างกาย: IVF, ICSI, embryo transfer, oocyte / embryo donation, gestational surrogacy",
  "ตามนิยาม CDC IUI ไม่นับเป็น ART",
  "ไทย: พ.ร.บ.คุ้มครองเด็กที่เกิดโดยอาศัยเทคโนโลยีช่วยการเจริญพันธุ์ทางการแพทย์ พ.ศ. 2558"],
 ["Surrogacy ดูเป็นเรื่องกฎหมายแต่ต้องใช้ embryo transfer จึงเป็น ART"],[3,25]),
S("unexplained-iui","Unexplained infertility และ IUI",
 "",
 ["ตรวจพื้นฐานปกติครบ ไม่ท้อง 1 ปี first treatment → ovarian stimulation with IUI","ข้อใดถูกเรื่อง IUI → ไม่รับประกันการตั้งครรภ์ สำเร็จราว 10–20% ต่อรอบ"],
 ["Unexplained = ไข่ตก + ท่อเปิด + โพรงมดลูกปกติ + semen ปกติ หลัง ≥ 12 เดือน",
  "<b>OS-IUI 3–4 รอบ → IVF</b> (ESHRE 2023); clomiphene 50–150 mg หรือ letrozole 2.5–7.5 mg วันละครั้ง 5 วันต้นรอบ",
  "IUI ฉีดอสุจิที่ล้างแล้วเข้าโพรงมดลูก 24–36 ชม. หลัง hCG; <b>ปฏิสนธิที่ ampulla</b> → ต้องมีท่อเปิด ≥ 1 ข้าง",
  "เหมาะกับ mild male factor, unexplained, cervical factor, donor sperm; <b>ท่อตันสองข้าง → IVF · severe male factor → ICSI</b>",
  "เสี่ยง: ครรภ์แฝด, OHSS"],
 ["ฉีดอสุจิตัวเดียวเข้าไข่ = ICSI ไม่ใช่ IUI","First treatment ในคู่อายุน้อย → ยังไม่ใช่ IVF"],[21,43]),
S("art-limits","IVF / ART ใช้ไม่ได้ในใคร: แยกไข่กับมดลูก",
 "",
 ["IVF ด้วยไข่ตัวเองใช้ไม่ได้ในโรคใด → Turner syndrome (ตัวลวง MRKH, Asherman, Kallmann, Sheehan)","ใครใช้ ART แล้วยังอุ้มครรภ์เองไม่ได้ → androgen insensitivity + blind vaginal pouch"],
 ["ถามสองคำถามแยกกัน: <b>มีไข่ไหม · มีมดลูกไหม</b>",
  "<b>Turner (45,X)</b>: ไม่มีไข่ มีมดลูก → donor oocyte แล้วอุ้มเองได้ (ประเมินหัวใจ / aorta ก่อน เสี่ยง dissection; ใส่ตัวอ่อนครั้งละ 1)",
  "<b>MRKH (46,XX)</b>: มีไข่ ไม่มีมดลูก → ไข่ตัวเอง + surrogate",
  "<b>CAIS (46,XY)</b>: ไม่มีทั้งไข่และมดลูก → อุ้มเองไม่ได้ · Swyer (46,XY): มีมดลูก → donor oocyte",
  "Kallmann / Sheehan: มีไข่ → gonadotropin กระตุ้นได้; severe oligozoospermia → ICSI"],
 ["โจทย์สองปีถามคนละด้าน: ถาม<b>ไข่ตัวเอง</b> → Turner; ถาม<b>อุ้มเอง</b> → CAIS (Turner กลายเป็นตัวลวง)"],[26,38]),
S("heterotopic","Heterotopic pregnancy หลัง ART",
 "",
 ["ปัจจัยเพิ่ม combined intrauterine + ectopic pregnancy → assisted reproduction / ovulation induction (ตัวลวง IUD, COC, previous CS)"],
 ["ธรรมชาติราว 1/30,000 → หลัง ART ราว <b>1/100</b>: ไข่ตกหลายใบ + ย้ายหลายตัวอ่อน + ท่อผิดปกติเดิม",
  "ทำ ART แล้วปวดท้อง / free fluid แม้เห็น IUP → ต้องดู adnexa ทุกครั้ง; β-hCG ช่วยน้อย",
  "อยากเก็บ IUP → <b>laparoscopic salpingectomy</b>; ห้าม systemic methotrexate และห้ามขูดมดลูก"],
 ["IUD เป็นปัจจัยของ ectopic เดี่ยวเมื่อท้องทั้งที่ใส่ ไม่ใช่ heterotopic"],[8]),
S("myoma-fertility","Myoma ในคนวางแผนตั้งครรภ์",
 "",
 ["30 ปี FIGO type 5 ขนาด 4 cm ไม่มีอาการ วางแผนท้องปีหน้า → expectant management"],
 ["<b>ดันโพรงมดลูกไหม</b>: type 0–2 → hysteroscopic myomectomy ก่อนตั้งครรภ์ · type 5–7 ไม่มีอาการ → เฝ้าดู",
  "Myomectomy ที่ไม่จำเป็น → พังผืด ต้องเว้นตั้งครรภ์ เสี่ยงมดลูกแตก / ผ่าคลอด",
  "COC / GnRH agonist กดไข่ตก ไม่เหมาะกับคนอยากท้อง",
  "เริ่ม folic acid; บอกว่าก้อนอาจปวดจาก red degeneration ขณะท้อง"],
 ["คำว่า ‘ปีหน้าจะท้อง’ ล่อให้ผ่าก่อน"],[32]),
])
grs=[semen,cause,inv,tx]
for g in grs: g['sections'].sort(key=lambda s:-rot(s['members']))
grs.sort(key=lambda g:-rot([k for s in g['sections'] for k in s['members']]))
for g in grs:
    for s in g['sections']:
        if not s['trend']: del s['trend']
o=dict(tag="Infertility",title="Infertility",intro=fx("<ul>"
 "<li>ข้อสั้น ความจำ + ตรรกะ: <b>semen analysis</b> (คำเรียก ค่า WHO วิธีเก็บ) ออกบ่อยสุด รองลงมาคืออ่านประวัติหาสาเหตุ, HSG และ ovarian reserve</li>"
 "<li>แกนคิดเป็นด่าน: <b>อสุจิ → ไข่ตก → ท่อนำไข่ → โพรงมดลูก</b> ด่านไหนยังไม่ตรวจคือ next step</li>"
 "<li>นิยาม 12 เดือน (อายุ ≥ 35 ตรวจที่ 6 เดือน, ≥ 40 ส่งต่อทันที — RTCOG GY 65-023)</li>"
 "<li>อยากมีบุตร = ห้ามให้ฮอร์โมนกดไข่ตก: endometriosis → laparoscopy, unexplained → OS-IUI, ท่อตันสองข้าง → IVF, PCOS → letrozole</li>"
 "<li>ช้อยเปลี่ยนคำตอบ: ไม่มี anovulation → tubal; ไม่มี HSG → laparoscopy; ค่า sperm ต้องดูปีของ WHO</li></ul>"),groups=fx(grs))
out("infertility",o)
h={k for g in grs for s in g['sections'] for k in s['members']}
print('missing groups',[i for i,v in GR.items() if set(v)-h])
for g in grs: print(g['title'],rot([k for s in g['sections'] for k in s['members']]),[(s['id'],rot(s['members']),len(s['members'])) for s in g['sections']])
