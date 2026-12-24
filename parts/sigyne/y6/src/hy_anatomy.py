# สรุป High-yield MCQ แท็ก Anatomy → si/data_obgyn/sum_mcq_anatomy.js
import sys;sys.path.insert(0,"parts/sigyne/y6")
from hylib import groups,out
TAG="Anatomy";GR=groups(TAG)
used=set()
def G(*n): used.update(n);return [k for i in n for k in GR[i]]
rot=lambda ms:len({m.rsplit('|',1)[0] for m in ms})
def S(id,title,trend,asked,pattern,pearls,members): return dict(id=id,title=title,trend=trend,asked=asked,pattern=pattern,pearls=pearls,members=members)
g=[("Hysterectomy: ตัดอะไร เก็บอะไร",[
S("subtotal-hysterectomy","Subtotal (supracervical) hysterectomy + BSO — เอ็นใดไม่ถูกตัด","ออกซ้ำเกือบทุกปี เปลี่ยนแค่ช้อย",
["Subtotal hysterectomy with BSO, which structure is NOT sacrificed? → uterosacral ligament","ligament ใด NOT cut (มีทั้ง cardinal และ uterosacral) → cardinal ligament","Structure ที่ intact after subtotal hysterectomy → uterosacral ligament"],
["<b>Subtotal = เหลือ cervix → เอ็นที่พยุง cervix อยู่ครบ</b>: cardinal + uterosacral (level I support)",
"<b>ถูกตัด</b>: round ligament, broad ligament, uterine artery (ascending branch) ที่ระดับใกล้ internal os",
"<b>+ BSO → ตัด infundibulopelvic (= suspensory ligament of ovary)</b> ซึ่งมี ovarian vessels อยู่ข้างใน",
"<b>Total hysterectomy</b> → ตัด cardinal + uterosacral เพิ่ม แล้วเปิด vagina",
"เหลือ cervix → ยังต้อง<b>คัดกรองมะเร็งปากมดลูกต่อ</b> และอาจมี cyclic spotting"],
["ช้อยมี uterosacral ตัวเดียว → ตอบ uterosacral; ชุดที่มี <b>ทั้ง cardinal และ uterosacral</b> ทางกายวิภาคถูกทั้งคู่ คีย์เลือก <b>cardinal</b>",
"Suspensory ligament ชื่อคล้ายตัวพยุงมดลูก แต่คือ IP ligament ของรังไข่ — มี BSO ต้องขาด",
"ชุดที่มีช้อย ureteric vessels ไม่ได้ถูกตัดเช่นกันในทางกายวิภาค แต่คำตอบที่ถามคือ uterosacral"],
G(1,7,8,14)),
S("ovary-preservation","Hysterectomy แบบเก็บรังไข่ — ไม่ต้องตัด IP ligament","คู่ตรงข้ามของเรื่อง BSO",
["Hysterectomy with ovarian preservation, structure ที่ไม่ต้องตัด → infundibulopelvic ligament","ตัวลวง: utero-ovarian ligament, cardinal, uterosacral, uterine artery, round ligament"],
["<b>เก็บรังไข่ = ตัด utero-ovarian ligament</b> (+ tube) ชิดมดลูก <b>เก็บ IP ligament</b>",
"รังไข่ได้เลือดจาก ovarian artery (จาก aorta ผ่าน IP ligament) + ovarian branch ของ uterine artery; ตัดมดลูกแล้วเหลือทาง IP ทางเดียว",
"<b>เอารังไข่ออก (BSO) = ตัด IP ligament</b> → ต้องเห็น ureter ก่อนหนีบ",
"Ovarian vein ขวาลง IVC, ซ้ายลง left renal vein"],
["สลับ utero-ovarian กับ IP บ่อย — ถามว่าตัดเส้นนี้แล้วรังไข่ยังมีเลือดไหม"],
G(3,13)),
]),
("Ureter กับการผ่าตัดนรีเวช",[
S("ureter-injury-site","ตำแหน่งที่ ureter บาดเจ็บบ่อยสุดตอนตัดมดลูก","คำตอบเดียวทุกปี",
["Most common site of ureteric injury during abdominal hysterectomy → at the level of the uterine artery","ตัวลวง: IP ligament, pelvic brim, UVJ / vaginal angle, uterosacral, medial leaf of broad ligament"],
["<b>ระดับ uterine artery ใน cardinal ligament</b> ureter ลอดใต้หลอดเลือด (water under the bridge) ห่าง cervix ราว <b>1.5–2 cm</b>",
"ทางเดิน: ข้าม pelvic brim ที่ common iliac bifurcation ใกล้ IP ligament → medial leaf ของ broad ligament → ใต้ uterine artery → anterior vaginal fornix → bladder trigone",
"จุดเสี่ยงรอง: IP ligament / pelvic brim (ตอนทำ BSO), vaginal angle / UVJ (ตอนเย็บมุม cuff)",
"ป้องกัน: เลาะ bladder ลงให้พอ, skeletonize uterine artery, หนีบชิดมดลูก, เห็น ureter ก่อนผูก IP",
"เสี่ยงเพิ่ม: endometriosis, myoma ใหญ่, เคยผ่าตัด, มะเร็ง, เลือดออกมาก"],
["จำว่าต้องเห็น ureter ก่อนผูก IP แล้วเผลอตอบ IP — <b>ตัดมดลูก → uterine artery; ตัดรังไข่ → IP ligament</b>"],
G(2,9,11)),
S("ureter-injury-presentation","Ureteric injury หลังผ่าตัด endometriosis — วินิจฉัย","ไข้ + ปวดเอวข้างเดียวหลังตัดมดลูก",
["หลัง laparoscopic hysterectomy เพราะ endometriosis: right flank pain T 38 °C BP ปกติ bowel sound ปกติ → ureteric injury","2 wk หลังผ่า 5 ชม. + จี้ endometriotic cyst: ไข้ + left flank pain → ureteric injury"],
["<b>Flank pain ข้างเดียว + ไข้ + ผ่าตัดยาก (endometriosis / ใช้ energy)</b> = ureteric injury",
"<b>เวลา</b>: ถูกตัด / ผูก → รู้ใน 24–72 ชม.; <b>thermal injury</b> → ไม่กี่วันถึง 2 สัปดาห์ ช่วงแรกดูปกติ",
"อาการอื่น: ascites / urinoma, น้ำไหลทางช่องคลอด (ureterovaginal fistula), ileus; creatinine อาจปกติถ้าเสียข้างเดียว",
"แยก: bowel injury = peritonitis + ileus / sepsis · hematoma = Hct ลด HR เร็ว · cuff cellulitis = ตกขาวเหม็น กดเจ็บ cuff · bladder injury = hematuria ปัสสาวะน้อย / รั่วเร็ว",
"รักษา: ureteral stent หรือ percutaneous nephrostomy; ขาดมาก → ureteroneocystostomy (ส่วนล่าง) + consult urology"],
["ไข้หลังตัดมดลูกอย่ารีบตอบ cuff cellulitis — ดูตำแหน่งปวด","Bowel sound ปกติทำให้ bowel injury น้อยลง"],
G(5,10)),
S("ureter-injury-ix","สงสัย ureteric injury — ส่งตรวจอะไร","ดูว่าช้อยมีภาพแบบใด",
["สงสัย ureteric injury หลังผ่าตัด investigation → intravenous pyelography","2 วันหลัง laparoscopic hysterectomy ใน severe endometriosis ไข้ + flank pain → ultrasound kidneys and pelvis (ตัวลวง UA + culture, blood culture, empirical ATB)"],
["<b>ต้องเห็นทางเดินปัสสาวะ</b>: ปัจจุบัน <b>CT urography</b> = ตัวหลัก (เห็นจุดรั่ว / urinoma); ช้อยรุ่นเก่า = <b>IVP</b>",
"<b>Ultrasound ไต + เชิงกราน</b> = คัดกรองเร็ว ดู hydronephrosis และ fluid collection",
"Cystoscopy + retrograde pyelography เมื่อภาพไม่ชัดหรือจะใส่ stent",
"น้ำในท้อง / drain: <b>creatinine สูงกว่า serum</b> = ปัสสาวะ",
"ส่ง UA, culture, creatinine คู่กัน และดู creatinine ก่อนฉีดสี"],
["เคสไข้ + flank pain หลังผ่ากล้อง: รุ่นพี่ตอบ UA + culture (คิดว่า UTI) แต่คลังตอบ <b>ultrasound</b> เพราะต้องไม่พลาด ureteric injury","UA ปกติไม่ตัดโรค — ureter ถูกผูกสนิทอาจไม่มี hematuria"],
G(4,15)),
]),
("กายวิภาคปากมดลูกและการตรวจภายใน",[
S("pelvic-exam-endometriosis","หลักการตรวจภายใน","ข้อความถูก / ผิด",
["Which statement about pelvic examination is correct? → endometriosis ให้เน้นคลำ uterosacral ligaments และ rectovaginal septum"],
["<b>Endometriosis</b>: คลำ cul-de-sac, uterosacral ligament, RV septum → ใช้ <b>rectovaginal exam</b>",
"Pap smear <b>ทำตามรอบคัดกรอง</b> ไม่ใช่ทุกครั้งที่ใส่ speculum",
"ไม่ทา antiseptic ก่อนเก็บสิ่งส่งตรวจ เพราะรบกวน cytology / culture; ใช้น้ำหล่อลื่นแต่น้อย",
"Bimanual ใช้ 1 หรือ 2 นิ้วตามช่องคลอด (เด็ก / atrophy ใช้นิ้วเดียว); ใส่ speculum ก่อน bimanual",
"ปัสสาวะทิ้งก่อนตรวจ มี chaperone"],
["ช้อยที่มี never, every time, always มักผิด"],
G(6)),
S("parametrium","Parametrium = cardinal ligament","ถามจับคู่ชื่อ",
["Which ligament corresponds to the parametrium? → cardinal ligament"],
["<b>Cardinal (Mackenrodt / transverse cervical) ligament</b> = ส่วนหนาของ parametrium ยึด cervix + upper vagina กับ pelvic sidewall",
"ข้างในมี uterine vessels และ ureter ลอดผ่าน",
"มะเร็งปากมดลูกลาม parametrium = <b>FIGO IIB</b>; ถึง pelvic wall / hydronephrosis = IIIB; ตรวจด้วย PR",
"Broad ligament = แผ่น peritoneum คลุม ไม่ใช่ตัวพยุง; uterosacral = ไปด้านหลังหา sacrum; round = ไป labia majora ผ่าน inguinal canal"],
["ชื่อ broad ligament ชวนเลือกเพราะอยู่ข้างมดลูก"],
G(16)),
S("scj-hpv","ตำแหน่งรอยโรค HPV ที่ปากมดลูก = squamocolumnar junction","เชื่อมกับเรื่อง cervix",
["Most common site of HPV-related cervical lesions → squamocolumnar junction"],
["<b>SCJ / transformation zone</b>: immature squamous metaplasia แบ่งตัวมาก HPV เข้าถึง basal cell ง่าย → CIN และมะเร็งเริ่มที่นี่",
"E6 ทำลาย <b>p53</b>, E7 จับ <b>Rb</b>",
"Pap smear / colposcopy ต้องได้หรือเห็น transformation zone; หลังหมดระดู SCJ เลื่อนเข้า endocervix",
"วัยรุ่น / ตั้งครรภ์ / COC → ectropion SCJ อยู่ด้านนอก"],
["มะเร็งส่วนใหญ่เป็น squamous แต่ไม่ได้เริ่มที่ ectocervix ซึ่งเยื่อบุโตเต็มที่แล้ว"],
G(12)),
])]
gs=[]
for t,ss in g:
    gs.append(dict(title=t,sections=sorted(ss,key=lambda s:-rot(s['members']))))
gs.sort(key=lambda x:-rot([m for s in x['sections'] for m in s['members']]))
miss=set(GR)-used;assert not miss,miss
for x in gs: print(rot([m for s in x['sections'] for m in s['members']]),x['title'],[(s['id'],rot(s['members']),len(s['members'])) for s in x['sections']])
out("anatomy",dict(tag=TAG,title="Anatomy",intro="<ul><li>เกือบทั้งหมดเป็น <b>กายวิภาคที่ใช้ตอนตัดมดลูก</b>: เอ็นใดถูกตัด / ไม่ถูกตัด และ <b>ureter บาดเจ็บ</b> ตรงไหน มาแบบไหน ส่งตรวจอะไร</li><li>ถามตัวเองสองคำถาม: <b>cervix ยังอยู่ไหม</b> (อยู่ = cardinal + uterosacral ไม่ถูกตัด) และ <b>รังไข่ยังอยู่ไหม</b> (อยู่ = IP ligament ไม่ถูกตัด)</li><li>Ureter: ตัดมดลูก → บาดเจ็บที่ระดับ <b>uterine artery</b>; ไข้ + ปวดเอวข้างเดียวหลังผ่าตัด endometriosis = <b>ureteric injury</b> จนกว่าจะพิสูจน์ว่าไม่ใช่</li><li>เรื่องย่อยที่ออกครั้งเดียว: parametrium = cardinal ligament, SCJ กับ HPV, หลักการตรวจภายใน</li></ul>",groups=gs))
