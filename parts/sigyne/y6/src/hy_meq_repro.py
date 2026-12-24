import sys,re
sys.path.insert(0,"parts/sigyne/y6")
from hylib import out
def S(id,title,trend,asked,flow,pattern,kw,ddx,pearls,members):
    d=dict(id=id,title=title,trend=trend,asked=asked,flow=flow,pattern=pattern,kw=kw,ddx=ddx,pearls=pearls,members=members)
    return {k:v for k,v in d.items() if v!=[] }
esc=lambda s:re.sub(r'<(?!/?(?:b|ul|li)>)','&lt;',s)
W=lambda o:esc(o) if isinstance(o,str) else [W(x) for x in o] if isinstance(o,list) else {k:(v if k=='members' else W(v)) for k,v in o.items()} if isinstance(o,dict) else o
M=lambda p,*n:[f"{p}#{i}" for i in n]
a3,a4,a8="SI133|Ro404|MEQ","SI134|Ro401|MEQ","SI133|Ro408|MEQ"

case=dict(tag="repro",style="case",title="Reproductive & family planning",
intro="<ul><li>เคสที่ออกซ้ำที่สุดคือ <b>secondary amenorrhea หลังขูดมดลูก → Asherman syndrome</b> เดินผังเดียวกันทุกครั้ง: problem list → UPT → TSH / prolactin → PCT → E+P challenge → Dx → hysteroscopic adhesiolysis</li><li>เคสอื่นถามเป็นตอนท้ายของเคส gyn / onco: endometrioma (ทางเลือกรักษา + อยากมีบุตร), EIN (ตัดมดลูกหรือฮอร์โมน), surgical menopause หลังตัดรังไข่</li><li>จุดร่วมของคะแนน: <b>UPT ก่อนเสมอ</b>, แปลผลทั้งบวกและลบ, และถาม <b>ความต้องการมีบุตร</b>ก่อนเลือกการรักษา</li><li>ข้อสอบเปิดทีละตอน ผลตอนถัดไปบอกว่าผู้ออกข้อสอบเดินตามลำดับ challenge test</li></ul>",
groups=[
 dict(title="Secondary amenorrhea",sections=[
 S("asherman","Asherman syndrome: secondary amenorrhea หลังขูดมดลูก","เคสเดิมเปลี่ยนรายละเอียด (GP, อายุ, placenta previa) ออกทั้งสองรุ่น",
  ["Write the problem list","What is the first / single most important initial investigation?","UPT, TSH, prolactin ปกติ → What would you do next?","PCT negative → What would you request next?","E+P challenge negative + FSH / E2 ปกติ → Dx พร้อมเหตุผล และทำอะไรต่อ","Name one procedure that both confirms the diagnosis and treats it","What is the treatment?"],
  ["เปิดเคส: ขาดระดู 1 ปี เคยแท้งแล้วขูดมดลูก ± ผ่าคลอดจาก placenta previa → problem list","ถามการตรวจแรก → UPT (ชุดที่ไม่มีประวัติตอบคู่ TVS ได้)","ให้ผล UPT ลบ TSH / prolactin ปกติ → PCT","ให้ผล PCT ลบ (TVS ปกติ) → E+P challenge ± FSH","ให้ผล E+P ลบ FSH 3–8, E2 120–150 → Asherman syndrome + เหตุผล","ปิดด้วย hysteroscopy + adhesiolysis และการป้องกันซ้ำ"],
  ["<b>Problem list</b>: อายุ + GPA · secondary amenorrhea 1 ปี · history of abortion s/p uterine curettage · history of cesarean section / placenta previa (ถามต่อเรื่องตกเลือด ล้วงรก ติดเชื้อ ไม่มีน้ำนม)","<b>UPT</b> อย่างเดียวก่อนเมื่อถาม single; เหตุผล: ตั้งครรภ์พบบ่อยสุด ไข่ตกก่อนระดูกลับได้ และขั้นต่อไปต้องให้ฮอร์โมน / ใส่เครื่องมือ","ผลลบ → <b>TSH + prolactin</b> (± FSH, LH, E2, TVS); มีสิวขนดกเพิ่ม testosterone, DHEAS, 17-OHP","<b>PCT</b>: MPA 10 mg/วัน 5–10 วัน ดูเลือดใน 2–7 วันหลังหยุด; มีเลือด = estrogen พอ ทางออกเปิด → anovulation เช่น PCOS; ไม่มี = estrogen ต่ำ หรือเยื่อบุ / ทางออกเสีย","<b>E+P challenge</b>: conjugated estrogen 1.25 mg/วัน หรือ estradiol 2 mg/วัน 21 วัน + MPA 10 mg/วัน ใน 5–10 วันสุดท้าย (หรือ COC 1 แผง); มีเลือด = ขาด estrogen → FSH สูง POI / ต่ำ-ปกติ hypothalamus-pituitary; ไม่มีเลือด = uterine / cervical cause","<b>Dx + เหตุผล</b>: Asherman syndrome เพราะ (1) เคยขูดมดลูกและระดูหายช่วงนั้น (2) E+P ลบ = end organ (3) FSH, E2 ปกติ = แกน HPO และรังไข่ทำงาน (4) UPT ลบ TSH / PRL ปกติ","<b>Hysteroscopy with adhesiolysis</b> ยืนยัน + รักษาในครั้งเดียว ตัดใต้การมองเห็น ± US นำทาง; ไม่มีกล้องใช้ SIS / HSG ก่อน","<b>หลังเลาะ</b>: intrauterine balloon / catheter หรือ hyaluronic acid gel + estrogen ± progestin, ประเมินโพรงซ้ำหลัง 2–3 รอบระดู; บอกเรื่องเป็นซ้ำ (30–66%) และครรภ์หน้าเสี่ยงแท้ง คลอดก่อนกำหนด placenta accreta spectrum"],
  ["secondary amenorrhea","s/p uterine curettage","urine pregnancy test","TSH, prolactin","progesterone challenge test: MPA 10 mg 5–10 days","withdrawal bleeding","estrogen–progesterone challenge test 21 days","end-organ / outflow tract cause","normal FSH and estradiol","Asherman syndrome (intrauterine adhesions)","hysteroscopic adhesiolysis","prevent re-adhesion: balloon / hyaluronic acid gel, estrogen"],
  ["Cervical stenosis (ปวดเป็นรอบ + hematometra)","POI (FSH สูง)","Hypothalamic amenorrhea / Sheehan syndrome (E2 ต่ำ)","PCOS / anovulation (PCT บวก)","Hyperprolactinemia, thyroid disease","Endometrial tuberculosis เป็นสาเหตุของพังผืด"],
  ["เขียน amenorrhea เฉย ๆ โดยไม่ระบุ <b>secondary</b> เสียคะแนน","อย่าสรุป Asherman หรือข้ามไป hysteroscopy / MRI ก่อนเดิน PCT → E+P แม้ในชีวิตจริงทำ FSH / E2 / SIS เลยได้","ตอบแค่ hysteroscopy ไม่พอ ต้องมี <b>adhesiolysis</b>; HSG / SIS / TVS รักษาไม่ได้","ห้าม blind curettage ซ้ำ; ห่วงทองแดง / ห่วงฮอร์โมนไม่ใช้เป็นตัวกั้น (AAGL / ESGE 2017)","TVS ปกติไม่ตัดพังผืด (2D TVS ไวราว 52%)","ก่อนให้ estrogen ถาม VTE, มะเร็งเต้านม, โรคตับ, migraine with aura","SI133 Ro408: คีย์รุ่นพี่ลืมตอบส่วน ‘ทำอะไรต่อ’"],
  M(a3,1,2,3,4,5)+M(a8,1,2,3,4,5)+M(a4,1,2,3,4,5,6)),
 S("pregnancy-first","หญิงวัยเจริญพันธุ์ขาดระดู ไม่คุมกำเนิด: pregnancy vs anovulation","ถามสั้น DDx 2 อย่าง + investigation 3 อย่าง",
  ["Give 2 differential diagnoses","Give 3 appropriate investigations"],
  ["25 ปี G0 เคยรอบสม่ำเสมอ ขาดระดู อยากมีบุตร ปวดหน่วงท้องน้อย → DDx 2 อย่าง","ถามต่อ investigation 3 อย่าง"],
  ["<b>DDx 1 = pregnancy</b> ระบุทั้ง intrauterine และ <b>ectopic</b> (ขาดระดู + ไม่คุมกำเนิด + ปวดท้องน้อย)","<b>DDx 2 = anovulation เช่น PCOS</b>; อื่น ๆ hypothyroidism, hyperprolactinemia, functional hypothalamic amenorrhea","<b>Ix</b>: 1) <b>UPT</b> 2) <b>TVS</b> ดูถุงครรภ์ ก้อนปีกมดลูก น้ำใน cul-de-sac ลักษณะรังไข่ 3) <b>TSH + prolactin</b>","ไม่ตั้งครรภ์และ TSH / PRL ปกติ → FSH, E2 หรือ PCT ต่อ"],
  ["intrauterine pregnancy","ectopic pregnancy","anovulation / PCOS","urine pregnancy test first","transvaginal ultrasound","TSH and prolactin"],
  ["Ectopic pregnancy","PCOS","Hypothyroidism","Hyperprolactinemia","Functional hypothalamic amenorrhea"],
  ["เริ่มด้วย PCT = ไม่ได้คะแนน ต้องตัดการตั้งครรภ์ก่อนให้ฮอร์โมน","โจทย์ให้ LMP 2 เดือนแต่ขาดระดู 4 เดือน ขัดกัน — อย่าคำนวณอายุครรภ์จากระดู ใช้ hCG + TVS","prolactin สูงได้เองขณะตั้งครรภ์ แปลหลังรู้ผล UPT"],
  M("SI134|Ro404|MEQ",1,2))]),
 dict(title="Endometriosis กับการมีบุตร",sections=[
 S("endometrioma","Endometriotic cyst: ทางเลือกรักษา และอยากมีบุตรหลังผ่าตัด","ตัวแปรหลักคือความต้องการมีบุตร",
  ["Describe all the treatment options comprehensively","ถุงน้ำแตก ผ่าตัดแล้ว อยากมีบุตรทันที → What advice would you give?"],
  ["30 ปี ก้อนท้องน้อย → ซักประวัติ","ปวดระดูมากขึ้น + US right ovarian cyst → Dx endometriotic cyst","ถามทางเลือกรักษาทั้งหมด","ปวดท้องเฉียบพลัน → ruptured cyst, laparotomy","อยากมีบุตรทันที → คำแนะนำ"],
  ["<b>ประเมินก่อน</b>: ปวด ขนาด ลักษณะสงสัยมะเร็ง ความต้องการมีบุตร; เล็ก ไม่มีอาการ → ติดตามด้วย TVS","<b>ยา</b>: NSAIDs (mefenamic acid 500 mg tid) · first line progestin (dienogest 2 mg/วัน, DMPA, implant, LNG-IUS) หรือ CHC ต่อเนื่อง · second line GnRH agonist + add-back / GnRH antagonist · ดื้อยาจึง aromatase inhibitor","<b>ผ่าตัด</b>: laparoscopic ovarian cystectomy + ตัด / จี้รอยโรค + adhesiolysis เมื่อดื้อยา ถุง >3–4 cm ที่มีอาการหรือโต สงสัยมะเร็ง แตก / บิดขั้ว แล้วให้ฮอร์โมนต่อถ้ายังไม่อยากมีบุตร (LNG-IUS / CHC ≥18–24 เดือน)","<b>Definitive</b>: hysterectomy ± BSO เฉพาะมีบุตรพอและรักษาอื่นไม่ได้ผล แล้วให้ MHT","<b>อยากมีบุตร</b>: หยุดฮอร์โมน ประเมิน ovarian reserve / EFI → IUI / IVF","<b>คำแนะนำหลังผ่าตัด</b>: ตั้งครรภ์ได้เลยเมื่อแผลหาย (4–6 สัปดาห์) ไม่มีแผลที่มดลูก · <b>รีบภายใน 6–12 เดือน</b>เพราะเป็นซ้ำและ reserve ลด · ไม่กินฮอร์โมนกดโรค · เพศสัมพันธ์ทุก 1–2 วันช่วงไข่ตก · folic acid 400 mcg/วัน · ตรวจ semen, AMH / AFC","ไม่ตั้งครรภ์ใน 6–12 เดือน หรือ EFI ต่ำ → ส่ง ART; นัดฟังชิ้นเนื้อ"],
  ["NSAIDs","progestin: dienogest 2 mg/day","combined hormonal contraceptive","GnRH agonist + add-back","laparoscopic ovarian cystectomy","fertility desire","ovarian reserve (AMH / AFC)","conceive as soon as recovered, within 6–12 months","no hormonal suppression while trying","refer IUI / IVF"],
  [],["ให้ TAH + BSO ทุกคนที่ไม่อยากมีบุตร = กว้างเกิน (คีย์รุ่นพี่เขียนแบบนี้)","ฮอร์โมนไม่เพิ่มโอกาสตั้งครรภ์ (ESHRE 2022) — ให้คุมกำเนิดหรือกดโรคก่อน = ไม่ได้คะแนน","ไม่ต้องเว้นนานแบบ myomectomy; laparotomy ที่ไม่ผ่ามดลูกคลอดทางช่องคลอดได้","cystectomy ลด ovarian reserve จึงไม่ผ่า routine ก่อน IVF"],
  M("SI133|Ro401|MEQ",3,5))]),
 dict(title="เลือกการรักษา EIN และดูแล menopause",sections=[
 S("ein-choice","EIN: hysterectomy หรือ hormonal therapy","ให้เลือกพร้อมเหตุผล",
  ["How would you choose the treatment between hysterectomy and hormonal therapy?"],
  ["45 ปี AUB + สิว หนวด อ้วน → DDx PCOS / endometrial hyperplasia-carcinoma","ส่งตรวจ + endometrial sampling → EIN / carcinoma","วางแผนรักษา แล้วให้เลือก hysterectomy กับฮอร์โมน"],
  ["ถาม <b>ความต้องการมีบุตร</b>ก่อน และต้องแยกมะเร็งร่วมแล้ว","<b>ไม่ต้องการบุตร / ผ่าตัดได้ → total hysterectomy ± BSO</b>: หายขาด ตรวจมะเร็งซ่อนได้ ไม่ต้องขูดซ้ำ; การเก็บรังไข่คุยเป็นราย","<b>ต้องการบุตร / เสี่ยงผ่าตัดสูง / ปฏิเสธผ่าตัด → LNG-IUS 52 mg หรือ megestrol / MPA ต่อเนื่อง</b>","ติดตาม <b>endometrial biopsy ทุก 3–6 เดือน</b> → หายแล้วรีบตั้งครรภ์ / ส่ง ART → มีบุตรครบแล้วตัดมดลูก","ไม่ตอบสนองใน 6–12 เดือน หรือกลายเป็นมะเร็ง → hysterectomy","ทั้งสองทาง: ลดน้ำหนัก คุมเบาหวาน; อายุ 45 ปีบอกตรง ๆ ว่าโอกาสตั้งครรภ์ด้วยไข่ตัวเองต่ำมาก"],
  ["desire for fertility","exclude concurrent carcinoma","total hysterectomy ± BSO = definitive","LNG-IUS / progestin","repeat endometrial biopsy every 3–6 months","shared decision","weight reduction"],
  ["Endometrial carcinoma ที่ซ่อนอยู่","PCOS / AUB-O"],
  ["เลือกฮอร์โมนโดยไม่มีแผน biopsy = ไม่ได้คะแนน; เลือดหยุดไม่ได้แปลว่ารอยโรคหาย","คีย์รุ่นพี่บรรทัดหนึ่งเขียนสลับว่าให้ progestin เมื่อไม่อยากมีบุตร","ห้าม endometrial ablation และ supracervical hysterectomy ใน EIN"],
  M("SI133|Ro403|MEQ",6)),
 S("surgical-menopause","Surgical menopause: ร้อนวูบวาบหลังตัดรังไข่ข้างสุดท้าย","ตอนท้ายของเคส ovarian torsion",
  ["After the operation she has hot flushes and cannot sleep. What advice would you give?"],
  ["30 กว่าปี ปวดท้องเฉียบพลัน → Dx torsion ของ dermoid cyst ในรังไข่ข้างเดียวที่เหลือ","ตัดรังไข่ข้างนั้น มดลูกยังอยู่","หลังผ่าตัดร้อนวูบวาบ นอนไม่หลับ → คำแนะนำ"],
  ["อธิบาย: ไม่มีรังไข่แล้ว estrogen ลดทันที = <b>surgical menopause</b> รักษาได้","<b>Hormone therapy</b> = estrogen + <b>progestogen เพราะยังมีมดลูก</b> เช่น transdermal estradiol 100 µg/วัน + micronized progesterone 200 mg ก่อนนอน 12 วันต่อเดือน","ข้อห้าม: มะเร็งเต้านม, VTE / stroke, โรคตับรุนแรง, เลือดออกไม่ทราบสาเหตุ; เริ่มเมื่อเคลื่อนไหวได้ดี","ใช้ถึง <b>อายุหมดระดูตามธรรมชาติราว 50–51 ปี</b> แล้วทบทวน","ใช้ฮอร์โมนไม่ได้: SSRI / SNRI หรือ neurokinin receptor antagonist (fezolinetant 45 mg, elinzanetant 120 mg — ACOG CPG 13, 2026)","พฤติกรรม: ห้องเย็น เลี่ยงกาแฟ แอลกอฮอล์ อาหารเผ็ด; ระยะยาว: แคลเซียม วิตามินดี weight-bearing exercise ตรวจ BMD ดูแลหัวใจ","การมีบุตร: ไข่บริจาค + ดูแลจิตใจ; นัด 4–12 สัปดาห์"],
  ["surgical menopause","estrogen + progestogen (uterus intact)","contraindications: breast cancer, VTE, liver disease","until natural age of menopause","SSRI / SNRI, NK receptor antagonist","sleep hygiene","bone and cardiovascular protection","oocyte donation counselling"],
  [],["ให้ estrogen เดี่ยวทั้งที่ยังมีมดลูก = ผิด; ตัดมดลูกแล้วจึงใช้ estrogen อย่างเดียว","ดูก่อนว่าเหลือรังไข่หรือไม่และมดลูกยังอยู่ไหม (เคสนี้รายละเอียดผ่าตัดเป็นส่วนที่คลังเติม)","ให้แต่ยานอนหลับหรือบอกว่าหายเอง = ไม่ได้คะแนน","dermoid cyst ไม่ใช่ข้อห้ามของฮอร์โมน"],
  M("SI134|Ro408|MEQ",5))])])

seq=dict(tag="repro",style="seq",title="Reproductive & family planning",
intro="<ul><li>Long answer ของแท็กนี้หนักที่ <b>contraception</b>: วิธีกิน COC, หลังคลอดให้นม, implant, DMPA, emergency contraception</li><li>รองลงมาคือ <b>amenorrhea</b>: สาเหตุตาม compartment และ progesterone challenge test ซึ่งเป็นความรู้ชุดเดียวกับเคส Asherman</li><li>โจทย์มักกำหนด <b>จำนวนที่ต้องตอบ</b> (4 วิธี, 5 ยา, 3 side effects) บางข้อตรวจเฉพาะคำตอบแรก ๆ จึงเขียนตัวที่มั่นใจที่สุดก่อน พร้อมขนาดยาและเวลา</li></ul>",
groups=[
 dict(title="Contraception",sections=[
 S("dmpa","DMPA: กลไกเลือดออก การดูแล และ side effects","ถามครบชุดในเคสเดียว",
  ["ใช้ DMPA 7–8 เดือน มีเลือดซึม → explain the mechanism of bleeding","How would you manage it?","List the side effects of DMPA"],[],
  ["<b>กลไก</b>: progestin สูงต่อเนื่องกด HPO → E2 ต่ำ → <b>endometrium บาง ฝ่อ</b> → หลอดเลือดผิวขยาย ผนังบาง เปราะ stroma พยุงไม่ดี → <b>unscheduled / breakthrough bleeding</b> (ไม่ใช่การลอกแบบระดู)","<b>ดูแล 1</b>: ตัดสาเหตุอื่น — <b>UPT</b>, วันฉีดล่าสุด (ห่างเกิน 15 สัปดาห์ต้องระวังตั้งครรภ์), speculum / PV หา cervicitis, polyp, รอยโรคปากมดลูก, STI","<b>ดูแล 2</b>: reassure มักลดลงเมื่อใช้ต่อ ฉีดตรงนัดทุก 12–13 สัปดาห์","<b>ดูแล 3</b>: NSAIDs 5–7 วัน เช่น mefenamic acid 500 mg วันละ 2–3 ครั้ง; ออกมาก / นานและไม่มีข้อห้าม → COC ขนาดต่ำหรือ estrogen 10–20 วัน","<b>ดูแล 4</b>: ไม่ดีขึ้น → TVS และเปลี่ยนวิธี (RTCOG GY 65-025: AUB ขณะใช้ฮอร์โมนนาน 3–6 เดือนให้ประเมินซ้ำ)","<b>Side effects</b>: unscheduled bleeding · amenorrhea ราว 50% ที่ 1 ปี · <b>delayed return of fertility</b> · BMD ลด (กลับคืนได้) · น้ำหนักขึ้น · headache, breast tenderness, bloating, mood change"],
  ["atrophic endometrium","fragile superficial vessels","unscheduled bleeding","rule out pregnancy and infection","reassurance","NSAIDs 5–7 days","short-course COC / estrogen","amenorrhea","delayed return of fertility","reversible BMD loss"],
  ["Pregnancy","Cervicitis (chlamydia / gonorrhea)","Endometrial / cervical polyp","Myoma","Thyroid disease"],
  ["อธิบายว่าเยื่อบุหนาจาก estrogen = ผิดทิศ (นั่นคือ PCOS)","reassure อย่างเดียวได้บางส่วน ต้องตัดสาเหตุก่อน; หยุดยาทันทีหรือขูดมดลูกทุกราย = ไม่ได้","DMPA ไม่ทำให้เป็นหมันถาวร และไม่ต้องตรวจ DXA routine"],
  M("SI133|Ro408|SEQ 1",1,2,3)),
 S("implant","Contraceptive implant: ชนิด ตำแหน่งฝัง side effects","เน้นตัวเลข: จำนวนหลอด มิลลิกรัม ปี เซนติเมตร",
  ["How many types? rods, drug, duration","What is the correct insertion site?","Give 3 side effects"],[],
  ["<b>1 หลอด</b> Implanon NXT / Nexplanon = etonogestrel <b>68 mg</b> · <b>3 ปี</b>","<b>2 หลอด</b> Jadelle = levonorgestrel <b>75 mg/หลอด (รวม 150 mg)</b> · <b>5 ปี</b>","Progestin อย่างเดียว ฝังได้หลังคลอด 6 สัปดาห์แม้ให้นม เมื่อแน่ใจว่าไม่ตั้งครรภ์; ถุงยางสำรอง 7 วันถ้าไม่ได้ฝังใน 5 วันแรกของระดู; ห้ามในมะเร็งเต้านม","<b>ตำแหน่ง</b>: ต้นแขนด้านใน<b>ข้างไม่ถนัด</b> เหนือ medial epicondyle <b>8–10 cm</b> และหลังร่อง biceps–triceps <b>3–5 cm</b> (เหนือ triceps) ฝัง <b>subdermal</b> แล้วคลำแท่งยาได้","<b>Side effects</b>: unscheduled bleeding (พบบ่อยสุด) · amenorrhea · เจ็บ ช้ำ ติดเชื้อที่จุดฝัง · อื่น ๆ headache น้ำหนักขึ้น สิว เจ็บเต้านม"],
  ["etonogestrel 68 mg, 1 rod, 3 years","levonorgestrel 75 mg × 2 rods, 5 years","non-dominant arm","8–10 cm above medial epicondyle","subdermal, palpable after insertion","unscheduled bleeding","amenorrhea","local site infection"],
  [],["คีย์รุ่นพี่เขียนขนาด 65 / 70 mg — ที่ถูก 68 และ 75 mg ต่อหลอด","คีย์ให้ฝังในร่อง biceps–triceps = ฉลากเก่า; ปัจจุบันเลี่ยงร่องเพราะมี brachial vessels, ulnar / median nerve","ฉลากสหรัฐปี 2026 ให้ etonogestrel ถึง 5 ปี แต่คำตอบมาตรฐานในไทยยังเป็น 3 ปี","คลำไม่ได้หลังฝัง → ใช้ถุงยางไปก่อน แล้วหาด้วย US / X-ray","ตอบ VTE ซึ่งเป็นผลของ estrogen = ผิดหลัก"],
  M("SI134|Ro402|SEQ 2",1,2,3)),
 S("coc-counsel","วิธีกิน COC 21 เม็ด และเมื่อลืมกินยา","เขียนเป็นคำแนะนำผู้ป่วยทีละขั้น",
  ["Counsel a woman on how to take a 21-tablet combined oral contraceptive pack"],[],
  ["<b>ก่อนเริ่ม</b>: วัดความดัน ถามข้อห้าม — migraine with aura, VTE, สูบบุหรี่อายุ ≥35 ปี, หลังคลอดใหม่ให้นม","<b>เริ่มวันที่ 1–5 ของระดู</b> ได้ผลทันที; ช้ากว่านั้นใช้ถุงยาง 7 วัน","วันละ 1 เม็ดเวลาเดิมจนครบ <b>21 เม็ด → หยุด 7 วัน</b> (ระดูมาใน 2–3 วัน) → เริ่มแผงใหม่วันที่ 8 แม้ระดูยังไม่หมด","<b>ลืม 1 เม็ด</b>: กินทันทีที่นึกได้ เม็ดต่อไปเวลาเดิม ไม่ต้องใช้วิธีเสริม","<b>ลืม ≥2 เม็ดติดกัน</b> (US SPR 2024): กินเม็ดล่าสุดทันที ทิ้งเม็ดก่อนหน้า + ถุงยาง / งดเพศสัมพันธ์จนกินครบ 7 วัน","ลืมใน<b>สัปดาห์ที่ 3</b> → ต่อแผงใหม่ไม่เว้น; ลืมใน<b>สัปดาห์แรก</b>และมีเพศสัมพันธ์ใน 5 วันก่อน → พิจารณายาคุมฉุกเฉิน","3 เดือนแรกมีคลื่นไส้ คัดเต้านม เลือดกะปริบกะปรอยได้ ไม่ต้องหยุด; อาเจียน / ท้องเสียรุนแรง ≥48 ชม. ใช้ถุงยางร่วม","<b>มาทันที</b>: ปวดน่อง เจ็บอก หอบ ปวดศีรษะรุนแรง ตามัว ปวดท้องมาก; ไม่กัน STI; แจ้งถ้าใช้ rifampicin / ยากันชัก"],
  ["BP and contraindications","start day 1–5","1 tablet daily, same time","21 days on, 7 days off","new pack on day 8","missed 1 pill","missed ≥2 pills: condom 7 days","warning signs of VTE / stroke","no STI protection"],
  [],["ไม่พูดเรื่องลืมยา = ได้บางส่วน","รอระดูหมดก่อนเริ่มแผงใหม่ = ผิด; เริ่มแผงใหม่ช้าเสี่ยงท้องที่สุด","คีย์รุ่นพี่ใช้วิธีลืมยาแบบเดิม (กินวันละ 2 เม็ด 2 วัน หรือทิ้งแผง) — คลังใช้ US SPR 2024"],
  M("SI133|Ro402|SEQ 2",1)),
 S("postpartum","คุมกำเนิดหลังคลอดภายใน 6 สัปดาห์ในแม่ที่ให้นม","หลักเดียว: ไม่มี estrogen",
  ["Give 4 contraceptive methods for a woman within 6 weeks postpartum who wishes to breastfeed"],[],
  ["1) <b>POP</b> 2) <b>Implant</b> (LNG 2 แท่ง 5 ปี / etonogestrel 1 แท่ง 3 ปี) 3) <b>IUD</b> copper หรือ LNG — ใส่ภายใน <b>48 ชม.</b> หรือรอ <b>≥4 สัปดาห์</b> 4) <b>ถุงยาง</b>","ตอบแทนได้: tubal sterilization (มีบุตรพอ), LAM (ให้นมเต็มที่ + ยังไม่มีระดู + ทารก &lt;6 เดือน), DMPA","<b>หลีกเลี่ยง COC / แผ่นแปะ / วงแหวน</b>: VTE สูง และ estrogen อาจลดน้ำนม — WHO category 4","ห้ามใส่ IUD เมื่อมีการติดเชื้อหลังคลอด; 48 ชม.–4 สัปดาห์เลี่ยงเพราะหลุดง่าย"],
  ["progestin-only pill","contraceptive implant","IUD within 48 h or ≥4 weeks","condom","avoid estrogen","VTE risk, milk supply"],
  [],["DMPA: คีย์รุ่นพี่ขีดฆ่าเพราะ WHO MEC เดิมเป็น category 3 ก่อน 6 สัปดาห์; คลังระบุว่าฉบับ 2025 ปรับเป็น 2 และ US MEC 2024 ให้ 1–2 — เลือก 4 วิธีแรกปลอดภัยกว่า","เขียน ‘ยาคุม’ เฉย ๆ ไม่ได้คะแนน ต้องระบุ progestin-only"],
  M("SI133|Ro407|SEQ 1",1)),
 S("emergency","Emergency contraception หลังถุงยางแตก","ตรวจเฉพาะสองวิธีแรกที่เขียน",
  ["มีเพศสัมพันธ์ 2 วันก่อน ถุงยางแตก → Give 2 contraceptive methods (only the first two scored)"],[],
  ["<b>Copper IUD</b> ภายใน <b>5 วัน</b> ได้ผลสูงสุดและคุมต่อได้ (ไม่ตั้งครรภ์ ไม่มี PID)","<b>Levonorgestrel 1.5 mg ครั้งเดียว</b> (หรือ 0.75 mg 2 ครั้งห่าง 12 ชม.) ดีที่สุดใน <b>72 ชม.</b> ใช้ได้ถึง 5 วันแต่ผลลด","อื่น: ulipristal 30 mg ภายใน 5 วัน; Yuzpe (EE 100 µg + LNG 0.5 mg × 2 ห่าง 12 ชม.)","หลังกิน: อาเจียนใน <b>3 ชม.</b> กินซ้ำ; ระดูไม่มาใน 3 สัปดาห์ → UPT; เริ่มคุมกำเนิดประจำ + ถุงยาง 7 วัน","ประเมิน STI และ <b>HIV PEP ภายใน 72 ชม.</b>"],
  ["copper IUD within 5 days","levonorgestrel 1.5 mg single dose","within 72 h (up to 5 days)","repeat if vomiting within 3 h","HIV PEP / STI"],
  [],["อย่าใส่ ulipristal เป็นสองวิธีแรก — สไลด์กำกับว่าไม่มีในไทย","ตอบยาคุมประจำ DMPA implant หรือทำหมัน = ไม่ได้คะแนน","LNG เลื่อนการตกไข่ ไม่ทำให้แท้ง ไม่ช่วยเมื่อไข่ตกแล้ว"],
  M("SI134|Ro401|SEQ 3",1))]),
 dict(title="Amenorrhea",sections=[
 S("pct-seq","Progesterone challenge test: จุดประสงค์ วิธีทำ แปลผล","ออกทั้งใน long answer และในเคส",
  ["Explain the purpose of the progesterone challenge test","Explain how the test is performed and interpreted"],[],
  ["<b>จุดประสงค์</b>: หาสาเหตุของการขาดระดู โดยดู 3 อย่าง — (1) มี estrogen พอสร้างเยื่อบุ (2) เยื่อบุตอบสนอง (3) ทางออกเปิด","<b>ก่อนทำ</b>: UPT ลบ (TSH / prolactin แล้ว) ถามข้อห้าม — มะเร็งเต้านม โรคตับ เลือดออกไม่ทราบสาเหตุ แพ้ progestin","<b>ยา</b>: <b>MPA 10 mg วันละครั้ง 5–10 วัน</b> แล้วหยุด (หรือ micronized progesterone 200 mg/วัน, dydrogesterone 20 mg/วัน)","<b>ดูเลือด</b> 2–7 วันหลังหยุด รอได้ถึง 14 วัน; spotting ก็นับว่าบวก","<b>บวก</b> → anovulation เช่น PCOS → ให้ cyclic progestin / COC กันเยื่อบุหนา","<b>ลบ</b> → estrogen ต่ำ (POI, hypothalamic) หรือเยื่อบุ / ทางออกผิดปกติ (Asherman, cervical stenosis) → FSH, E2, E+P challenge"],
  ["adequate endogenous estrogen","responsive endometrium","patent outflow tract","pregnancy excluded","MPA 10 mg/day 5–10 days","withdrawal bleeding 2–7 days after stopping","positive = anovulation","negative → E+P challenge / FSH"],
  [],["คีย์ลายมือสรุปผลลบว่า ‘รังไข่สร้าง estrogen ไม่ได้’ อย่างเดียว — ต้องมีเยื่อบุ / ทางออกด้วย","เลือดออก<b>หลังหยุดยา</b> ไม่ใช่ระหว่างกิน; ไม่ใช่การเร่งให้ระดูมา","จำนวนวันในสไลด์ (5–7) กับหนังสือ (7–10) ต่างกัน เขียน 5–10 วันครอบคลุมทั้งคู่"],
  M("SI134|Ro403|SEQ 1",1,2)),
 S("compartments-seq","สาเหตุ secondary amenorrhea แยก 4 compartment","ต้องได้อวัยวะ + 2 สาเหตุต่อช่อง",
  ["Give 1 physiologic cause, then name the organ and 2 pathologic causes for each of the four compartments"],[],
  ["<b>Physiologic</b>: pregnancy (lactation, menopause)","<b>I uterus / outflow tract</b>: Asherman syndrome, cervical stenosis","<b>II ovary</b>: POI (autoimmune), chemotherapy / pelvic radiation","<b>III anterior pituitary</b>: prolactinoma, Sheehan syndrome (empty sella)","<b>IV hypothalamus / CNS</b>: functional hypothalamic amenorrhea (พลังงานไม่พอ ออกกำลังหนัก เครียด), tumor / infiltrative disease / TBI","แยกด้วยผล: I = FSH, E2 ปกติ, E+P ลบ · II = FSH สูง E2 ต่ำ E+P บวก · III–IV = FSH ต่ำ / ปกติ E2 ต่ำ E+P บวก"],
  ["pregnancy","I uterus / outflow","II ovary","III anterior pituitary","IV hypothalamus / CNS","Asherman, cervical stenosis","POI, chemo / radiation","prolactinoma, Sheehan","functional hypothalamic amenorrhea"],
  [],["โจทย์ถาม <b>secondary</b> — อย่าใส่ MRKH, imperforate hymen, Kallmann ซึ่งเป็น primary","วางสาเหตุสลับช่องเสียทั้งคู่: Sheehan = III, Asherman = I"],
  M("SI133|Ro406|SEQ 1",1))]),
 dict(title="Endometriosis และ menopause",sections=[
 S("endometriosis-drugs","ยา 5 ตัวรักษา endometriosis","ปวดระดูรุนแรง + CDS nodularity",
  ["28 ปี severe dysmenorrhea, CDS nodularity, TRUS normal → Name 5 drugs"],[],
  ["1) <b>NSAIDs</b> (ibuprofen, mefenamic acid) 2) <b>COC</b> แบบรอบหรือต่อเนื่อง 3) <b>Progestin</b>: dienogest 2 mg/วัน, DMPA 150 mg IM ทุก 3 เดือน 4) <b>LNG-IUS 52 mg</b> 5) <b>GnRH agonist</b> เช่น leuprolide + add-back","สำรอง: GnRH antagonist (ไม่มี flare), implant, danazol, aromatase inhibitor <b>คู่กับยากดรังไข่</b>","ลำดับ: NSAIDs + COC / progestin → GnRH analogue","กลไกย่อ: ลด prostaglandin / กดไข่ตก / decidualization แล้วฝ่อ / ลด estrogen"],
  ["NSAIDs","combined oral contraceptive","dienogest / DMPA","LNG-IUS","GnRH agonist + add-back","GnRH antagonist","aromatase inhibitor"],
  ["Adenomyosis","Primary dysmenorrhea"],["copper IUD หรือ estrogen เดี่ยว = ผิด","เขียนชื่อซ้ำกลุ่ม (ibuprofen, mefenamic acid) นับเป็นตัวเดียว","SPRM ยังอยู่ในการวิจัย ไม่ควรใส่","ฮอร์โมนกดโรคไม่เพิ่มโอกาสตั้งครรภ์ (ESHRE 2022)"],
  M("SI133|Ro407|SEQ 2",2)),
 S("menopausal-symptoms","อาการวัยหมดระดู แบ่งตามระยะ","ใช้กรอบ early / intermediate / late ของสไลด์",
  ["Describe the symptoms that occur in menopausal women"],[],
  ["<b>ระยะต้น</b>: vasomotor (ร้อนวูบวาบ เหงื่อออกกลางคืน ใจสั่น) · นอนไม่หลับ · หงุดหงิด วิตกกังวล ซึมเศร้า · ปวดข้อ / กล้ามเนื้อ · ระดูไม่สม่ำเสมอช่วงก่อนหมด","<b>ระยะกลาง</b>: <b>GSM</b> — ช่องคลอดแห้ง คัน dyspareunia ปัสสาวะบ่อย แสบขัด กลั้นไม่อยู่ UTI ซ้ำ · libido ลด · ผิวแห้งบาง","<b>ระยะยาว</b>: osteoporosis / fracture (สันหลัง สะโพก ข้อมือ) · cardiovascular disease · cognitive decline","กลไก: ขาด estrogen → KNDy neuron ทำงานเกิน (vasomotor), เยื่อบุบาง pH สูง (GSM), osteoclast เด่น (กระดูกลดเร็ว 5–10 ปีแรก)"],
  ["estrogen deficiency","vasomotor symptoms: hot flushes, night sweats","insomnia, mood change","genitourinary syndrome of menopause","dyspareunia, vaginal dryness","osteoporosis and fracture","cardiovascular disease"],
  [],["เขียนแต่ vasomotor = ได้บางส่วน ต้องครบ 3 ระยะ","GSM ไม่หายเองและมักแย่ลง ต่างจากร้อนวูบวาบ","postmenopausal bleeding <b>ไม่ใช่อาการปกติ</b> ต้องหามะเร็งเยื่อบุ","ไม่ใช้ฮอร์โมนเพื่อป้องกันโรคหัวใจ"],
  M("SI134|Ro404|SEQ 2",1))])])
out("repro",W(case),"meq_case");out("repro",W(seq),"meq_seq")
