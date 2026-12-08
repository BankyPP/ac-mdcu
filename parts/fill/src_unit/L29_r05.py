import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r05.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G_UDT="""EAU/ESPU Guidelines on Paediatric Urology 2025 — Management of undescended testes; AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended 2018); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Undescended testes"""

# ---------- 41 ----------
mk(Q, 41, [20],
stem="""A 10-month-old boy is brought for evaluation of an empty left hemiscrotum noted since birth. Examination shows a firm, mobile, normal-sized ovoid mass in the perineum between the scrotum and the anus; it cannot be moved into the left hemiscrotum. The right testis is in the scrotum, and the phallus is normal. Which best describes this condition?""",
opts=["Retractile testis from a hyperactive cremasteric reflex",
"Undescended testis arrested along the normal path of descent",
"Ectopic testis from aberrant gubernacular migration",
"Ascending testis from failed spermatic cord elongation",
"Vanishing testis following intrauterine torsion"],
interp="""ถุงอัณฑะซ้ายว่างตั้งแต่เกิด คลำได้ testis ขนาดปกติที่ perineum ดันลงถุงไม่ได้ → อยู่นอกเส้นทางเคลื่อนลงปกติ → ถามการจำแนกพร้อมกลไก ต้องใช้หลักแยก true UDT (ค้างบนเส้นทาง) กับ ectopic (gubernaculum พาไปผิดที่)""",
why="""testis เคลื่อนลง 2 ระยะ: <b>transabdominal</b> (สัปดาห์ ~8–15 อาศัย INSL3 ยึด testis ไว้ใกล้ internal ring) และ <b>inguinoscrotal</b> (สัปดาห์ ~25–35 อาศัย androgen และ genitofemoral nerve นำ gubernaculum ลงถุง) · หยุด<b>บนเส้นทางปกติ</b> (intra-abdominal → inguinal canal → suprascrotal) = <b>true UDT</b> · พ้น external ring แล้ว<b>ถูก gubernaculum พาไปผิดทิศ</b> = <b>ectopic testis</b> พบบ่อยสุดที่ superficial inguinal pouch รองลงมาคือ perineum, femoral, pubopenile, ถุงฝั่งตรงข้าม · ectopic มักขนาดปกติ cord ยาว แต่<b>ไม่ลงเอง</b> → <b>orchidopexy</b> ตามเวลาเดียวกับ UDT (เริ่ม 6 เดือน เสร็จไม่เกิน 18 เดือน) · สไลด์หน้า 20 จัด <b>"Ectopic … 6. Perineal"</b> และลายมือไฟล์ 79 <b>"gubernaculum เกาะผิดที่ — testis locate ผิดที่"</b>""",
wrong={
"A":"""Retractile testis ลงถุงแล้วแต่ cremasteric reflex ดึงขึ้นตามแนว canal ไปที่ขาหนีบ ดึงลงถุงได้และค้างอยู่ ไม่ต้องผ่า — reflex ไม่พา testis ไป perineum · จะถูกถ้าเด็กชาย 4 ปีถุงว่างเวลาตกใจ คลำได้ testis ที่ขาหนีบ ดึงลงถุงได้และค้างอยู่หลังปล่อยมือ""",
"B":"""True UDT หยุดบนเส้นทางปกติ (intra-abdominal, canalicular, suprascrotal) — perineum อยู่นอกเส้นทางนี้ · จะถูกถ้าเด็กชาย 10 เดือนคลำได้ testis ในแนว inguinal canal ดึงลงได้แค่เหนือถุงอัณฑะแล้วเด้งกลับทันทีที่ปล่อย""",
"D":"""Ascending (acquired) testis เคยอยู่ในถุงแล้วขึ้นไปค้างที่ขาหนีบในวัยเรียน เพราะ cord ยาวไม่ทันการโต — ถุงว่างตั้งแต่เกิดและก้อนอยู่ perineum จึงไม่ใช่ · จะถูกถ้าเด็กชาย 8 ปีที่บันทึกตอน 2 ขวบว่าอัณฑะอยู่ในถุง ตอนนี้พบที่ขาหนีบดึงลงถุงไม่ได้""",
"E":"""Vanishing testis คือ testis บิดขาดเลือดในครรภ์จนเหลือ nubbin ที่ปลาย vas และ vessels คลำไม่ได้ — ก้อนขนาดปกติเคลื่อนได้ขัดกับภาวะนี้ · จะถูกถ้าเด็กชาย 1 ปีคลำอัณฑะขวาไม่ได้ ส่องกล้องพบ vas และ vessels ปลายตันเหนือ internal ring"""},
trap="""เห็นถุงว่างแล้วเรียกว่า undescended ทุกราย — ให้ดูว่าคลำได้ที่ไหน: บนเส้นทาง ring → canal → เหนือถุง = true UDT · นอกเส้นทาง = ectopic · ดึงลงถุงได้และค้าง = retractile""",
summary=[
"""Testis คลำได้นอกเส้นทางเคลื่อนลงปกติ = <b>ectopic testis</b> จาก <b>gubernaculum พาไปผิดที่</b>""",
"""True UDT (บนเส้นทาง): intra-abdominal · inguinal canal · suprascrotal""",
"""Ectopic: <b>superficial inguinal pouch พบบ่อยสุด</b> · perineal · femoral · pubopenile · transverse scrotal""",
"""การลง 2 ระยะ: transabdominal (INSL3 · ~8–15 wk) · inguinoscrotal (androgen + genitofemoral nerve · ~25–35 wk)""",
"""Ectopic ไม่ลงเอง → orchidopexy เริ่ม 6 เดือน เสร็จไม่เกิน 18 เดือน · มัก cord ยาว ดึงลงง่าย""",
"""Retractile = ดึงลงถุงได้และค้าง → ไม่ผ่า ตรวจปีละครั้งจนถึงวัยรุ่น (ขึ้นไปค้างใหม่ได้ถึง ~1/3)"""],
opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 20 จัด perineal ไว้ในกลุ่ม ectopic และลายมือไฟล์ 79 ให้กลไกว่า gubernaculum เกาะผิดที่ ตรงกับ EAU/ESPU Paediatric Urology 2025 · ข้อสังเกต: ลายมือไฟล์ 78 เขียน 'geminatorum' ซึ่งหมายถึง gubernaculum (สะกดผิด)""",
mnemonic="""<b>'บนทาง = Undescended · นอกทาง = Ectopic (Gubernaculum หลงทาง)'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 1 ปี ถุงขวาว่าง คลำได้ testis ที่ต้นขาด้านในใต้ inguinal ligament → femoral ectopic testis · orchidopexy ระวัง femoral vessels""",
"""ทารกชายถุงซ้ายว่าง แต่คลำได้ testis สองลูกในถุงขวา → transverse testicular ectopia มักมี inguinal hernia ร่วม ต้องมองหา Müllerian remnant ขณะผ่าตัด""",
"""เด็กชาย 9 เดือน คลำได้ testis ใต้ผิวหนังเหนือด้านข้างของ external ring → ectopic ใน superficial inguinal pouch · inguinal orchidopexy"""]
)

# ---------- 42 ----------
mk(Q, 42, [20],
stem="""A 1-year-old boy has an empty left hemiscrotum. Which testis location lies along the normal path of descent?""",
opts=["Superficial inguinal pouch","Perineum","Femoral triangle","Suprascrotal region","Contralateral hemiscrotum"],
interp="""เด็กชาย 1 ปี ถุงอัณฑะซ้ายว่าง → ถามว่าตำแหน่งใดอยู่บนเส้นทางเคลื่อนลงปกติ (= true UDT) ต้องรู้เส้นทาง internal ring → inguinal canal → external ring → scrotum และแยกจาก ectopic ที่ออกนอกแนว""",
why="""testis เริ่มที่<b>ขั้วล่างของไตใน retroperitoneum</b> แล้วเคลื่อนลงตาม gubernaculum ผ่าน <b>internal ring → inguinal canal → external ring → scrotum</b> · ค้างที่จุดใดบนเส้นนี้ = <b>true undescended testis</b>: <b>intra-abdominal</b> (เหนือ internal ring) · <b>canalicular</b> · <b>suprascrotal/ high scrotal</b> (พ้น external ring แต่ยังเหนือถุง) · ~80% ของ UDT คลำได้ ~20% คลำไม่ได้ · <b>ectopic</b> คือพ้น external ring แล้วเบี่ยงออกนอกแนว — superficial inguinal pouch (บ่อยสุดในกลุ่ม ectopic) · femoral · perineal · pubopenile · transverse scrotal · การแยกมีผลต่อการผ่าตัด: ectopic มัก cord ยาวดึงลงง่าย ส่วน true UDT ที่ค้างสูงอาจ vessels สั้นจนต้องทำ Fowler–Stephens · สไลด์หน้า 20 <b>"Undescended 1. Intra-abdominal 2. Inguinal 3. Suprascrotal"</b> และลายมือไฟล์ 79 วงเล็บตำแหน่ง 1–3 ว่า <b>"true."</b>""",
wrong={
"A":"""Superficial inguinal pouch อยู่ใต้ Scarpa's fascia เหนือด้านข้างของ external ring — testis ผ่าน ring แล้วเบี่ยงขึ้น จึงเป็น<b>ectopic ที่พบบ่อยที่สุด</b> และมักถูกเข้าใจว่าเป็น inguinal UDT · ไม่มีสถานการณ์ใดที่ตำแหน่งนี้นับเป็นเส้นทางลงปกติ เพราะอยู่นอกแนว external ring → scrotum เสมอ""",
"B":"""Perineal ectopic testis คลำได้ระหว่างถุงอัณฑะกับทวารหนัก ขนาดมักปกติ cord ยาว ทำ orchidopexy ได้ผลดี · ไม่มีสถานการณ์ใดที่ perineum อยู่บนเส้นทางลงปกติ เพราะ testis ไปถึงได้เมื่อ gubernaculum เบี่ยงไปด้านหลังถุงแทนการลงถุงตรง ๆ""",
"C":"""Femoral ectopic testis อยู่ต้นขาด้านในใต้ inguinal ligament พบน้อยมาก ต้องแยกจาก femoral hernia และต่อมน้ำเหลือง · ไม่มีสถานการณ์ใดที่ femoral triangle เป็นส่วนของเส้นทางลงปกติ เพราะอยู่ใต้ inguinal ligament นอกแนว internal ring → scrotum""",
"E":"""Transverse testicular ectopia: testis ทั้งสองลงช่อง inguinal ข้างเดียวกันไปอยู่ถุงเดียว มักมี inguinal hernia และอาจมี persistent Müllerian duct syndrome · ไม่มีสถานการณ์ใดที่ถุงฝั่งตรงข้ามเป็นเส้นทางลงปกติ เพราะ testis ต้องลงถุงฝั่งเดียวกันผ่านช่อง inguinal ข้างนั้น"""},
trap="""เห็นคำว่า inguinal แล้วเลือก superficial inguinal pouch — pouch นี้อยู่<b>นอก</b> external ring ใต้ผิวหนัง จึงเป็น ectopic · ไล่เส้นทาง internal ring → canal → external ring → ถุง: บนเส้น = true นอกเส้น = ectopic""",
summary=[
"""True UDT = ค้างบนเส้นทางลงปกติ: <b>intra-abdominal · inguinal (canalicular) · suprascrotal</b>""",
"""Ectopic = พ้น external ring แล้วออกนอกแนว: superficial inguinal pouch (บ่อยสุด) · femoral · perineal · pubopenile · transverse scrotal""",
"""เส้นทาง: retroperitoneum → internal ring → inguinal canal → external ring → scrotum ตาม gubernaculum""",
"""UDT คลำได้ ~80% · คลำไม่ได้ ~20% (intra-abdominal/ canalicular/ peeping 50–60% · ฝ่อ ~30% · ไม่มี ~20%)""",
"""Transverse ectopia มักมี inguinal hernia ± persistent Müllerian duct syndrome""",
"""ไม่ลงเองทั้ง true และ ectopic → orchidopexy 6–18 เดือน"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 20 แบ่งตำแหน่ง 1–3 เป็น undescended และ 4–7 เป็น ectopic ลายมือไฟล์ 79 กำกับ true/ectopic ตรงกัน และตรงกับ EAU/ESPU Paediatric Urology 2025 · ข้อสังเกต: ลายมือไฟล์ 79 เขียน rare คลุมเฉพาะ transverse scrotal ถึง femoral ส่วน superficial pouch เป็น ectopic ที่พบบ่อยที่สุด""",
mnemonic="""<b>'I–I–S เดินตามทาง (Intra-abdominal · Inguinal · Suprascrotal) = true'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 2 ปี คลำได้ testis ใต้ผิวหนังเหนือหัวหน่าวที่โคนองคชาต → pubopenile ectopic testis · orchidopexy""",
"""เด็กชาย 14 เดือน ดึง testis จากขาหนีบลงได้แค่เหนือถุงแล้วเด้งกลับทันที → suprascrotal (gliding) testis เป็น true UDT ไม่ใช่ retractile → orchidopexy""",
"""เด็กชาย 1 ปี ส่องกล้องพบ testis ในช่องท้องห่าง internal ring หลายเซนติเมตร vessels สั้น → high intra-abdominal UDT · พิจารณา Fowler–Stephens"""]
)

# ---------- 43 ----------
mk(Q, 43, [21],
stem="""A 9-month-old boy is referred because his right testis could not be felt at a well-child visit. In the clinic the room is cold, and he is crying and squirming on his mother's lap. Before concluding that the testis is nonpalpable, which approach most improves the accuracy of his examination?""",
opts=["Examine him squatting in a catcher position",
"Squeeze the scrotum firmly before palpating the groin",
"Examine him warm and relaxed in a frog-leg position",
"Repeat the examination under general anesthesia",
"Examine him standing while he performs Valsalva"],
interp="""ทารก 9 เดือนคลำอัณฑะขวาไม่ได้ แต่ตรวจในห้องเย็นขณะเด็กร้องดิ้น → cremasteric reflex ดึง testis หนีขึ้น → ถามวิธีทำให้การตรวจแม่นก่อนสรุปว่า nonpalpable ต้องใช้หลักตรวจขณะเด็ก relax""",
why="""ความเย็น ความกลัว และการสัมผัสต้นขาด้านในกระตุ้น <b>cremasteric reflex</b> ดึง testis ขึ้นขาหนีบ ทำให้ retractile testis ถูกเรียกเป็น UDT หรือคลำไม่เจอ · วิธีที่ถูก: <b>ห้องอุ่น มืออุ่น เด็กสงบ</b> นอนหงาย<b>ท่า frog-leg</b> หรือนั่งขัดสมาธิ ดูถุงอัณฑะก่อนว่าเจริญดีหรือแฟบ → มือหนึ่ง<b>รีดจาก anterior superior iliac spine ไปตาม inguinal canal ลงหา pubis</b> (นิ้วลื่นด้วยเจลหรือสบู่ช่วยได้) อีกมือรอรับที่ถุง · ดึงลงถุงได้และค้างหลังปล่อย = <b>retractile</b> · ดึงลงได้แต่เด้งกลับทันที = UDT · ตรวจดีแล้วยังไม่เจอ = <b>nonpalpable</b> → ส่งศัลยแพทย์โดยไม่ต้องทำ US · ประเมินร่วมว่า genitalia ปกติไหม เป็นข้างเดียวหรือสองข้าง · สไลด์หน้า 21 ลายมือไฟล์ 79 <b>": PE ขณะ relax."</b>""",
wrong={
"A":"""ท่า squatting (baseball catcher) ลดแรง cremaster และเพิ่มแรงดันในท้องดัน testis ลงมา ใช้ได้ดีในเด็กโตที่ร่วมมือ — ทารก 9 เดือนยังนั่งยองค้างไม่ได้ · จะถูกถ้าเด็กชาย 6 ปีที่ร่วมมือดี นอนตรวจคลำอัณฑะขวาไม่ชัด ให้นั่งยองแล้วคลำได้ที่ขาหนีบ""",
"B":"""การบีบถุงอัณฑะก่อนกระตุ้น cremasteric reflex ให้ testis หนีขึ้นยิ่งคลำไม่เจอ ลำดับที่ถูกคือรีดจากขาหนีบด้านบนลงหาถุง · ไม่มีสถานการณ์ใดที่การบีบถุงแรง ๆ ก่อนคลำขาหนีบช่วยหา testis ได้แม่นขึ้น เพราะทั้งเจ็บและกระตุ้น reflex ในทุกวัย""",
"D":"""Examination under anesthesia ตัด cremaster และความเกร็งได้จริง และ AUA ให้ทำทุกรายก่อนผ่าตัด nonpalpable testis — แต่ไม่ใช่สิ่งแรกเมื่อสภาพการตรวจในคลินิกยังไม่เหมาะ · จะถูกถ้าเด็กชาย 1 ปีที่ตรวจในห้องอุ่นขณะสงบหลายครั้งแล้วยังคลำอัณฑะขวาไม่ได้ และกำลังเริ่มผ่าตัด""",
"E":"""ท่ายืน + Valsalva ใช้ตรวจ varicocele (หลอดเลือดดำโป่งเมื่อแรงดันเพิ่ม) ไม่ช่วยหา testis และทารกทำตามคำสั่งไม่ได้ · จะถูกถ้าวัยรุ่นชาย 15 ปีรู้สึกถ่วงที่ถุงอัณฑะซ้าย นอนตรวจไม่พบอะไร ให้ยืนเบ่งจึงคลำได้หลอดเลือดขดเป็นกลุ่ม"""},
trap="""สรุปว่า 'nonpalpable' จากการตรวจครั้งเดียวในห้องเย็นตอนเด็กร้อง แล้วข้ามไป US หรือดมยาสลบ — ต้องแก้สภาพการตรวจก่อน: อุ่น สงบ frog-leg รีดจากขาหนีบลงถุง""",
summary=[
"""ตรวจ testis ให้แม่น = <b>ห้องอุ่น มืออุ่น เด็กสงบ ท่า frog-leg หรือนั่งขัดสมาธิ</b> · เด็กโตใช้ squatting""",
"""เทคนิค: รีดจาก ASIS ตาม inguinal canal ลง pubis ด้วยนิ้วลื่น อีกมือรอที่ถุง — ห้ามเริ่มจากบีบถุง""",
"""ดึงลงถุงได้และค้าง = retractile (ไม่ผ่า ตรวจปีละครั้ง) · ดึงได้แต่เด้งกลับ = UDT""",
"""ประเมินร่วม: genitalia ปกติหรือ ambiguous · ข้างเดียวหรือสองข้าง · คลำได้หรือไม่ได้""",
"""AUA: UDT ที่ไม่ลงภายใน 6 เดือน (corrected) → refer ศัลยแพทย์ · ไม่ทำ US ก่อน refer""",
"""ก่อนผ่าตัด nonpalpable testis ทุกราย → examination under anesthesia ซ้ำ"""],
opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 21 ให้ Diagnosis ด้วย History and Physical Examination และลายมือไฟล์ 79 เขียน 'when relax' กับ 'PE ขณะ relax.' ตรงกับ AUA Cryptorchidism 2014 (amended 2018) และ EAU/ESPU 2025 ที่แนะนำท่า frog-leg หรือขัดสมาธิ · สไลด์ไม่ได้ลงเทคนิคการรีด แต่หลัก relax พอตัดสินคำตอบ""",
mnemonic="""<b>'อุ่น–สงบ–กบ แล้วค่อยรีดจากขาหนีบลงถุง'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 3 ปี ตรวจท่า frog-leg ในห้องอุ่นพบ testis ซ้ายที่ขาหนีบ ดึงลงถุงได้และค้างอยู่ → retractile testis ไม่ต้องผ่า ตรวจตำแหน่งปีละครั้ง""",
"""เด็กชายอ้วน 2 ปี คลำ testis ขวาไม่ได้เพราะไขมันหัวหน่าวหนา → กดไขมันลงแล้วรีดซ้ำด้วยนิ้วลื่น ถ้ายังไม่เจอจึงส่งต่อ ไม่ต้องทำ US""",
"""ทารกชาย 1 เดือน ถุงขวาแฟบเล็กกว่าข้างซ้ายชัด → บ่งว่า testis ไม่เคยลงถุง (ต่างจาก retractile ที่ถุงเจริญดี) นัดตรวจซ้ำจนถึง 6 เดือน corrected"""]
)

# ---------- 44 ----------
mk(Q, 44, [21],
stem="""A term newborn has a small phallus with penoscrotal hypospadias and a bifid, hyperpigmented scrotum. No gonads are palpable on either side despite careful examination in a warm room. The infant is feeding well, and vital signs are normal. What is the most appropriate next step?""",
opts=["Reexamine at 6 months of corrected age before referral",
"Schedule diagnostic laparoscopy at 6 months of age",
"Perform an hCG stimulation test to confirm anorchia",
"Obtain scrotal and inguinal ultrasonography",
"Obtain karyotype and serum 17-hydroxyprogesterone"],
interp="""ทารกแรกเกิด hypospadias + gonad คลำไม่ได้ทั้งสองข้าง + ถุงอัณฑะดำคล้ำ → อาจเป็น DSD โดยเฉพาะ 46,XX CAH ที่ virilize → ถามขั้นต่อไป ต้องใช้หลักว่า bilateral nonpalpable หรือ ambiguous → karyotype ทันที""",
why="""ทารกที่ดูเหมือนชายแต่<b>คลำ gonad ไม่ได้ทั้งสองข้าง</b> โดยเฉพาะร่วมกับ <b>hypospadias</b> หรือ micropenis ให้ถือว่าเป็น <b>DSD จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> · ภาวะที่ต้องคิดก่อนคือ <b>46,XX congenital adrenal hyperplasia</b> (21-hydroxylase deficiency ~90–95% ของ CAH) ซึ่งเป็นทารกหญิงที่ถูก androgen ทำให้อวัยวะเพศคล้ายชาย · ถุงอัณฑะคล้ำบ่งว่า ACTH สูง · อันตรายคือ <b>salt-wasting crisis</b> (Na ต่ำ K สูง ช็อก) มักเกิดช่วงสัปดาห์ที่ 1–3 · AUA ให้<b>ปรึกษาผู้เชี่ยวชาญทันที</b>เพื่อประเมิน DSD: <b>karyotype</b> (± FISH/ PCR หา SRY) · <b>17-OHP</b> (เจาะหลัง 24–48 ชม.) · electrolytes และ glucose · US อุ้งเชิงกรานหา uterus · ยังไม่ระบุเพศและไม่ขลิบ · สไลด์หน้า 21 <b>"Normal male external genitalia"</b> และลายมือไฟล์ 79 <b>"bilat + ambiguous → karyotype"</b>""",
wrong={
"A":"""รอตรวจซ้ำถึง 6 เดือนใช้กับ UDT ที่ genitalia ปกติ เพราะยังลงเองได้ช่วงแรก — hypospadias + gonad คลำไม่ได้สองข้างต้องแยก CAH ทันที ก่อน salt-wasting crisis · จะถูกถ้าทารกชายครบกำหนดอายุ 2 เดือน อัณฑะขวาคลำได้ที่ขาหนีบ อัณฑะซ้ายและองคชาตปกติ""",
"B":"""Diagnostic laparoscopy เป็นขั้นตอนของ nonpalpable testis ในเด็กที่ยืนยันแล้วว่าเป็นชาย genitalia ปกติ — ทำก่อนรู้ karyotype อาจผ่าเจอ ovary · จะถูกถ้าเด็กชาย 7 เดือน องคชาตปกติ อัณฑะซ้ายปกติ อัณฑะขวาคลำไม่ได้ทั้งในคลินิกและใต้ยาสลบ""",
"C":"""hCG stimulation test (หรือ AMH/ inhibin B) ใช้ดูว่ามีเนื้อเยื่ออัณฑะทำงานไหมใน bilateral nonpalpable ที่ยืนยัน 46,XY และตัด CAH แล้ว — ทำก่อน karyotype ข้ามขั้น · จะถูกถ้าเด็กชาย 46,XY อายุ 6 เดือน องคชาตปกติ คลำอัณฑะไม่ได้ทั้งสองข้าง 17-OHP ปกติ และ AMH ตรวจไม่พบ""",
"D":"""US หา testis มี sensitivity ~45% specificity ~78% และ AUA ไม่แนะนำก่อน refer — ใน DSD จะทำ US อุ้งเชิงกรานหา uterus ร่วมด้วย แต่ไม่ใช่ขั้นตัดสิน · จะถูกถ้าทารกชาย 1 เดือนถุงอัณฑะบวม transilluminate ไม่ชัด แยก hydrocele กับ inguinal hernia ไม่ได้""",},
trap="""เห็น 'คลำอัณฑะไม่ได้' แล้วคิดแค่ UDT จึงรอ 6 เดือนหรือนัดส่องกล้อง — ถ้า<b>สองข้าง</b>หรือมี <b>hypospadias/ ambiguous</b> ต้องคิด DSD ก่อน: karyotype + 17-OHP + electrolytes ทันที""",
summary=[
"""Bilateral nonpalpable testes หรือ UDT + hypospadias/ ambiguous genitalia → <b>DSD workup ทันที: karyotype + 17-OHP</b>""",
"""ต้องคิดก่อน: <b>46,XX CAH</b> (21-hydroxylase deficiency) — ทารกหญิงที่ virilize · ถุงคล้ำจาก ACTH สูง""",
"""อันตราย: salt-wasting crisis (Na ต่ำ K สูง ช็อก) ช่วงสัปดาห์ที่ 1–3 → เจาะ electrolytes, glucose""",
"""ร่วม: US อุ้งเชิงกรานหา uterus · ยังไม่ระบุเพศ · ไม่ขลิบ · ทีม DSD""",
"""46,XY + CAH ปกติ + bilateral nonpalpable → AMH ± hCG stimulation test แยก anorchia""",
"""UDT ข้างเดียว genitalia ปกติ → รอลงเองถึง 6 เดือน corrected แล้ว refer"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 21 ให้ประเมิน Normal male external genitalia และลายมือไฟล์ 79 สรุป bilat + ambiguous → karyotype ตรงกับ AUA Cryptorchidism 2014 (amended 2018) ที่ให้ปรึกษาประเมิน DSD ทันทีในทารกที่คลำอัณฑะไม่ได้ทั้งสองข้าง · ลายมือไฟล์ 79 วงเล็บ XX ไว้ด้วย สอดคล้องกับการนึกถึง CAH ก่อน""",
mnemonic="""<b>'ไม่เจอสองลูก = เจาะโครโมโซมก่อน (XX CAH จนกว่าจะพิสูจน์ได้ว่าไม่ใช่)'</b>""",
guide="""AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes and DSD; Endocrine Society Clinical Practice Guideline on CAH due to 21-hydroxylase deficiency (2018)""",
variants=[
"""ทารกแรกเกิด hypospadias ระดับ glanular อัณฑะลงถุงปกติทั้งสองข้าง → hypospadias ทั่วไป ไม่ต้องทำ karyotype · ห้ามขลิบ เก็บหนังหุ้มไว้ซ่อม""",
"""ทารกอายุ 10 วัน อวัยวะเพศกำกวม อาเจียน ซึม Na 124 K 7.2 → salt-wasting CAH ให้ NSS, hydrocortisone ทันที""",
"""ทารก 46,XX มี phallus ใหญ่ ไม่มี gonad ในถุง 17-OHP สูงมาก US พบ uterus → CAH ที่ virilize ส่ง endocrine รักษาด้วย glucocorticoid ± mineralocorticoid"""]
)

# ---------- 45 ----------
mk(Q, 45, [21, 22],
stem="""An 8-month-old boy, born at term, is referred because his right testis has never been palpable. Repeated examinations in a warm, relaxed setting confirm a nonpalpable right testis, with a normal left testis and a normal phallus. An inguinal ultrasound at another hospital did not visualize the right testis, and the parents ask whether CT or MRI should be done next. What is the most appropriate next step?""",
opts=["CT of the abdomen and pelvis to locate the testis",
"MRI of the abdomen and pelvis under sedation",
"Examination under anesthesia with laparoscopy",
"Repeat ultrasonography by a pediatric radiologist",
"Observation, as the negative scan indicates absent testis"],
interp="""เด็ก 8 เดือน (พ้นช่วงลงเอง) อัณฑะขวาคลำไม่ได้แม้ตรวจถูกวิธี genitalia ปกติ US ไม่เห็น → ข้อมูลล่อให้ไล่ imaging ต่อ → ถามขั้นต่อไป ต้องใช้หลักว่า imaging ไม่เปลี่ยนการจัดการ ต้องผ่าตัดสำรวจอยู่ดี""",
why="""AUA ให้ <b>ไม่ทำ US หรือ imaging อื่นก่อน refer</b> เพราะแทบไม่ช่วยตัดสินใจ: US หา nonpalpable testis มี <b>sensitivity ~45% specificity ~78%</b> · MRI จับ intra-abdominal testis ได้เพียง ~55% และต้อง sedation · CT ให้รังสี · ภาพลบ<b>ตัดอัณฑะในท้องไม่ได้</b> ภาพบวกก็ยังต้องผ่าตัด จึงไม่เปลี่ยนแผน · ขั้นตอนที่ถูกคือ <b>examination under anesthesia</b> (บางรายคลำได้เมื่อหมด cremaster) ถ้ายังคลำไม่ได้ → <b>diagnostic laparoscopy</b> ซึ่งวินิจฉัยและรักษาในครั้งเดียว · EAU 2025 ผลส่องกล้อง: vessels เข้า canal ~40% (explore inguinal) · intra-abdominal ~40% · peeping ~10% · blind-ending vessels ~10% (vanishing) · สไลด์หน้า 21 ให้ <b>"Ultrasound – adjunct to physical examination"</b> ลายมือไฟล์ 79 <b>"textbook ไม่จำเป็น"</b> และหน้า 22 <b>"Laparoscopic diagnosis with possible orchidopexy or orchiectomy"</b>""",
wrong={
"A":"""CT มีรังสีต่ออัณฑะและไม่เปลี่ยนการผ่าตัดในเด็ก — ภาพลบยังต้องส่องกล้อง · จะถูกถ้าวัยรุ่นชาย 17 ปีที่ไม่เคยรักษา อัณฑะขวาคลำไม่ได้มาตลอด มาด้วยก้อนท้องน้อยขวาโตเร็ว ต้องหาก้อนและ staging มะเร็ง""",
"B":"""MRI ต้อง sedation จับ intra-abdominal testis ได้ราวครึ่งเดียว ผลลบไม่ตัดอัณฑะในท้อง จึงไม่ช่วยตัดสินใจ · จะถูกถ้าทารกอวัยวะเพศกำกวมที่ US อุ้งเชิงกรานไม่ชัด ทีม DSD ต้องการดู uterus และ gonad ก่อนวางแผนผ่าตัด""",
"D":"""ทำ US ซ้ำโดยผู้ชำนาญเพิ่มความแม่นได้บ้าง แต่ sensitivity ยังต่ำและผลไม่เปลี่ยนแผนผ่าตัด · จะถูกถ้าทารกอวัยวะเพศกำกวม US อุ้งเชิงกรานครั้งแรกมองไม่เห็น uterus เพราะลมในลำไส้ ต้องให้ pediatric radiologist ทำซ้ำ""",
"E":"""US ที่ไม่เห็น testis ไม่ได้แปลว่าไม่มี — ~50% ของ nonpalpable testis อยู่ในท้องหรือ peeping และอัณฑะในท้องเสี่ยงมะเร็งสูง · ไม่มีสถานการณ์ใดที่ US ลบอย่างเดียวพอยืนยัน absent testis จนให้เฝ้าดู เพราะต้องเห็นจากการผ่าตัดว่า vas และ vessels ปลายตัน"""},
trap="""เห็น 'US ไม่เห็นอัณฑะ' แล้วคิดว่าต้องตรวจละเอียดขึ้นด้วย CT/MRI หรือสรุปว่าไม่มีอัณฑะ — imaging ทุกชนิดตัดอัณฑะในท้องไม่ได้ · nonpalpable หลังตรวจดีแล้ว → EUA + diagnostic laparoscopy""",
summary=[
"""Unilateral nonpalpable testis ที่ genitalia ปกติ → <b>refer → EUA → diagnostic laparoscopy</b> · ไม่ต้อง imaging""",
"""AUA 2014: <b>ไม่ทำ US/ imaging ก่อน refer</b> · US sens ~45% spec ~78% · MRI จับ intra-abdominal ~55%""",
"""Imaging ลบ ≠ ไม่มีอัณฑะ · imaging บวกก็ยังต้องผ่า → ไม่เปลี่ยนแผน""",
"""ผลส่องกล้อง: vessels เข้า canal ~40% → explore inguinal · intra-abdominal ~40% · peeping ~10% · blind-ending ~10% = vanishing""",
"""Imaging มีที่ใช้: สงสัย DSD เพื่อหา Müllerian structures""",
"""เวลา: refer เมื่อไม่ลงภายใน 6 เดือน corrected · ผ่าตัดให้เสร็จภายใน 18 เดือน"""],
opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับ AUA Cryptorchidism 2014 (amended 2018) และ EAU/ESPU 2025 · จุดต่าง: สไลด์หน้า 21 ยังให้ US เป็น adjunct และลายมือไฟล์ 79 เขียน 'KCMH ทำหมด เผื่อไว้' คือแนวปฏิบัติท้องถิ่น ไม่ใช่ guideline · คำตอบนี้ยึด guideline ปัจจุบันซึ่งลายมือไฟล์ 79 ก็เขียนว่า textbook ไม่จำเป็น""",
mnemonic="""<b>'คลำไม่เจอ อย่าไล่ภาพ — ส่องกล้องเลย (Scope, not scan)'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 10 เดือน อัณฑะซ้ายคลำไม่ได้ US บอกว่าอยู่ใน inguinal canal → ยังต้อง EUA ก่อน ถ้าคลำได้ใต้ยาสลบทำ inguinal orchidopexy ได้เลย""",
"""เด็กชาย 1 ปี ส่องกล้องพบ testis อยู่ชิด internal ring → laparoscopic orchidopexy ในครั้งเดียวกัน""",
"""ทารกแรกเกิด hypospadias และคลำอัณฑะไม่ได้ทั้งสองข้าง → imaging อุ้งเชิงกรานมีที่ใช้ร่วมกับ karyotype เพื่อหา uterus"""]
)

# ---------- 46 ----------
mk(Q, 46, [21],
stem="""Parents of a 10-month-old boy with a nonpalpable left testis request MRI. Why is it not routinely recommended?""",
opts=["It exposes the infant to ionizing radiation",
"The testis may still descend spontaneously",
"Physical examination already localizes the testis",
"Hormonal therapy should be attempted before imaging",
"It needs anesthesia yet rarely alters management"],
interp="""เด็ก 10 เดือน nonpalpable testis พ่อแม่ขอ MRI → ถามเหตุผลที่ไม่ทำ MRI เป็น routine ต้องใช้หลัก: เด็กเล็กต้อง sedation/ GA และ sensitivity ไม่พอ ผลจึงไม่เปลี่ยนการผ่าตัด""",
why="""MRI ใช้เวลานานและเด็กเล็กต้องนิ่ง จึงต้อง <b>sedation หรือดมยาสลบ</b> · แต่ผลไม่ช่วยตัดสินใจ: meta-analysis (Pediatrics 2013) พบ MRI จับ <b>intra-abdominal testis ได้เพียง ~55%</b> และแย่ในอัณฑะที่ฝ่อ · ผลลบตัดอัณฑะในท้องไม่ได้ → ยังต้องส่องกล้อง · ผลบวกก็ยังต้องผ่าตัด → <b>ไม่เปลี่ยนแผน</b> แต่เด็กต้องดมยาสองรอบ · ทางที่คุ้มกว่าคือ <b>EUA + diagnostic laparoscopy</b> ในการดมยาครั้งเดียว ได้ทั้งวินิจฉัยและรักษา · AUA 2014 จึงให้ไม่ทำ US หรือ imaging อื่นก่อน refer · imaging มีที่ใช้เฉพาะสงสัย DSD เพื่อหา Müllerian structures · CT ไม่ใช้เพราะรังสี ionizing · สไลด์หน้า 21 หัวข้อ Investigation มี <b>"MRI"</b> และลายมือไฟล์ 78 <b>"ไม่ค่อยทำ ∵ เด็กต้องดมยาสลบ"</b>""",
wrong={
"A":"""รังสี ionizing เป็นข้อเสียของ CT ส่วน MRI ใช้สนามแม่เหล็กและคลื่นวิทยุ — เหตุผลนี้ใช้อธิบายการเลี่ยง CT ในเด็ก · ไม่มีสถานการณ์ใดที่ MRI ทำให้ได้รับรังสี ionizing จึงไม่มีเคสใดที่ข้อนี้เป็นเหตุผลของการไม่ทำ MRI""",
"B":"""Spontaneous descent ส่วนใหญ่เกิดใน 3 เดือนแรก หลัง 6 เดือน (corrected) แทบไม่เกิด — เด็ก 10 เดือนพ้นช่วงนั้นแล้ว · จะถูกถ้าทารกชายครบกำหนดอายุ 6 สัปดาห์ อัณฑะซ้ายคลำไม่ได้ genitalia ปกติ พ่อแม่ขอ MRI → ยังไม่ต้องตรวจเพราะอาจลงเอง นัดตรวจซ้ำ""",
"C":"""การตรวจร่างกายบอกตำแหน่งได้เฉพาะ testis ที่คลำได้ — อัณฑะซ้ายในโจทย์คลำไม่ได้ จึงใช้เหตุผลนี้ไม่ได้ · จะถูกถ้าเด็กชาย 1 ปีคลำ testis ซ้ายได้ชัดใน inguinal canal พ่อแม่ขอ MRI ก่อนผ่า → ไม่จำเป็นเพราะรู้ตำแหน่งแล้ว ทำ inguinal orchidopexy ได้เลย""",
"D":"""AUA ไม่แนะนำ hCG หรือ GnRH เพื่อให้อัณฑะลง เพราะสำเร็จเพียง ~20% และขึ้นกลับได้อีก ~20% · EAU ให้ GnRH เฉพาะ bilateral เพื่อ fertility · ไม่มีสถานการณ์ใดที่ต้องลองฮอร์โมนก่อนจึงจะทำ imaging เพราะฮอร์โมนไม่ใช่ขั้นบังคับก่อนการตรวจใด"""},
trap="""สับสนว่า MRI มีรังสีแบบ CT หรือใช้เหตุผล 'ยังลงเองได้' ซึ่งใช้กับทารกเล็ก — เหตุผลจริงคือ ต้องดมยา + ผลไม่เปลี่ยนแผน เพราะสุดท้ายต้อง EUA + laparoscopy อยู่ดี""",
summary=[
"""MRI ไม่ทำ routine ใน UDT เด็ก: <b>ต้อง sedation/ GA</b> + <b>ผลไม่เปลี่ยนการจัดการ</b>""",
"""MRI จับ intra-abdominal testis ~55% · ผลลบตัดอัณฑะในท้องไม่ได้ · ผลบวกก็ยังต้องผ่า""",
"""EUA + diagnostic laparoscopy = วินิจฉัยและรักษาในการดมยาครั้งเดียว""",
"""AUA 2014: ไม่ทำ US หรือ imaging ก่อน refer · US sens ~45% spec ~78%""",
"""CT = รังสี ionizing · imaging มีที่ใช้เมื่อสงสัย DSD (หา Müllerian structures)""",
"""Hormonal therapy ไม่แนะนำเพื่อให้อัณฑะลง (สำเร็จ ~20%)"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 21 ใส่ MRI ใต้ Investigation โดยไม่บอกข้อจำกัด แต่ลายมือไฟล์ 78 ('ไม่ค่อยทำ ∵ เด็กต้องดมยาสลบ') และไฟล์ 79 ('ไม่ทำ@KCMH' กับ 'ต้อง GA') ให้เหตุผลเรื่องดมยา · AUA 2014 (amended 2018) เพิ่มว่า imaging แทบไม่ช่วยตัดสินใจ คำตอบจึงรวมสองประเด็นนี้""",
mnemonic="""<b>'Scope, not scan — MRI ดมยาเปล่า สุดท้ายก็ต้องส่องกล้อง'</b>""",
guide="""AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Magnetic resonance imaging for locating nonpalpable undescended testicles: a meta-analysis. Pediatrics 2013""",
variants=[
"""เด็กชาย 18 เดือน 46,XY คลำอัณฑะไม่ได้ทั้งสองข้าง AMH ตรวจไม่พบ และ hCG stimulation ไม่มี testosterone ขึ้น → bilateral anorchia ผลเลือดช่วยตัดสินใจได้มากกว่า imaging""",
"""เด็กชาย 3 ปีที่อัณฑะซ้ายคลำไม่ได้และไม่เคยรักษา มาด้วยปวดท้องน้อยซ้ายเฉียบพลัน → นึกถึง torsion ของ intra-abdominal testis ส่องกล้องหรือผ่าตัดด่วน""",
"""เด็กชาย 1 ปี nonpalpable testis ส่องกล้องพบ testis อยู่ในท้องใกล้ internal ring → laparoscopic orchidopexy ในการดมยาครั้งเดียวกัน"""]
)

# ---------- 47 ----------
mk(Q, 47, [21],
stem="""A 32-year-old man presents with 2 months of dull right lower abdominal pain. As a child, his right testis was never in the scrotum, and he never underwent surgery. Examination shows an empty right hemiscrotum, a normal left testis, and a firm 9-cm right lower quadrant mass. Serum AFP is normal, β-hCG is mildly elevated, and LDH is elevated. What is the most likely histologic type of this tumor?""",
opts=["Embryonal carcinoma","Seminoma","Yolk sac tumor","Leydig cell tumor","Choriocarcinoma"],
interp="""ชาย 32 ปี อัณฑะขวาไม่เคยลงถุงและไม่เคยผ่าตัด มีก้อนท้องน้อยขวา AFP ปกติ β-hCG สูงเล็กน้อย LDH สูง → มะเร็งใน intra-abdominal testis → ถามชนิดเนื้อเยื่อ ต้องรู้ว่า UDT ที่ไม่ได้แก้เกิด seminoma บ่อยสุด""",
why="""UDT เพิ่มความเสี่ยงมะเร็งอัณฑะ <b>RR ~2.75–8</b> · ยิ่งตำแหน่งสูงยิ่งเสี่ยง <b>intra-abdominal สูงสุด</b> · กลไก: gonocyte ไม่ maturation กลายเป็น <b>germ cell neoplasia in situ (GCNIS)</b> ร่วมกับ testicular dysgenesis และความร้อน · ในอัณฑะที่<b>ค้างอยู่ไม่เคยแก้</b> มะเร็งเป็น <b>seminoma ~74%</b> ส่วนอัณฑะที่ทำ orchidopexy แล้วเกิดมะเร็ง กลับเป็น nonseminoma ~63% (J Urol 2009) · อายุที่พบ <b>3rd–4th decade</b> · marker เข้ากับ <b>pure seminoma</b>: AFP ปกติเสมอ · β-hCG สูงเล็กน้อยได้จาก syncytiotrophoblast · LDH สะท้อนขนาดก้อน · orchidopexy ก่อนอายุ 13 ปีลด RR เหลือ ~2.2 เทียบ ~5.4 ถ้าผ่าหลังจากนั้น (Swedish cohort, NEJM 2007) · สไลด์หน้า 21 <b>"3rd-4th decades of life, seminomas are the most common type"</b> และลายมือไฟล์ 79 <b>": testicular CA (esp. intraabdominal type.)"</b>""",
wrong={
"A":"""Embryonal carcinoma เป็นส่วนหลักของ mixed NSGCT marker ขึ้นได้ทั้ง AFP และ β-hCG เด่นในอัณฑะที่ทำ orchidopexy แล้ว — อัณฑะในท้องที่ไม่เคยแก้ + AFP ปกติเข้ากับ seminoma มากกว่า · จะถูกถ้าชาย 26 ปี ก้อนอัณฑะในถุงโตเร็ว AFP และ β-hCG สูงปานกลาง พยาธิพบแผ่นเซลล์ดั้งเดิมมี necrosis""",
"C":"""Yolk sac tumor สร้าง AFP สูงมาก (Schiller–Duval bodies) รูปแบบ pure พบในเด็กเล็กเป็นหลัก — AFP ปกติตัดทิ้งได้ · จะถูกถ้าเด็กชาย 2 ปี ก้อนในอัณฑะแข็งไม่เจ็บ AFP สูงเกินค่าปกติตามอายุมาก""",
"D":"""Leydig cell tumor เป็น sex cord–stromal tumor ไม่สัมพันธ์กับ UDT ไม่มี germ cell marker สร้าง androgen หรือ estrogen ทำให้เกิด precocious puberty หรือ gynecomastia · จะถูกถ้าเด็กชาย 7 ปีมีขนหัวหน่าว เสียงแตก คลำได้ก้อนเล็กในอัณฑะ testosterone สูง LH ต่ำ""",
"E":"""Choriocarcinoma ให้ β-hCG สูงมาก (มักหลายหมื่นถึงแสน) กระจายทางเลือดเร็วไปปอดและสมอง — β-hCG สูงเพียงเล็กน้อยไม่เข้ากับภาวะนี้ · จะถูกถ้าชาย 25 ปีไอเป็นเลือด CXR มีก้อนหลายก้อน β-hCG มากกว่า 100,000 IU/L ก้อนในอัณฑะเล็ก"""},
trap="""เห็น β-hCG สูงแล้วเลือก choriocarcinoma หรือคิดว่าก้อนในท้องต้องเป็น nonseminoma — pure seminoma มี β-hCG สูงเล็กน้อยได้ แต่ AFP ต้องปกติเสมอ · UDT ที่ไม่เคยแก้ = seminoma""",
summary=[
"""UDT ที่ไม่เคยแก้ (โดยเฉพาะ intra-abdominal) → มะเร็งบ่อยสุด = <b>seminoma</b> (~74%) อายุ 3rd–4th decade""",
"""RR มะเร็งอัณฑะใน UDT ~2.75–8 · orchidopexy ก่อน 13 ปี RR ~2.2 vs หลัง 13 ปี ~5.4""",
"""อัณฑะที่ orchidopexy แล้วเกิดมะเร็ง → nonseminoma เด่น (~63%)""",
"""Pure seminoma: AFP ปกติเสมอ · β-hCG สูงเล็กน้อยได้ · LDH สะท้อน bulk""",
"""อัณฑะข้างที่ลงปกติก็เสี่ยงขึ้นเล็กน้อย · orchidopexy ลดแต่ไม่ขจัดความเสี่ยง → สอน self-exam""",
"""UDT หลังวัยรุ่นที่อีกข้างปกติ → พิจารณา orchiectomy"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 21 เขียน seminomas are the most common type ในวัย 3rd–4th decades และลายมือไฟล์ 79 เน้น esp. intraabdominal ตรงกับ AUA 2014 และ systematic review ใน J Urol 2009 · ข้อเสริม: หลัง orchidopexy มะเร็งที่เกิดเป็น nonseminoma มากกว่า สไลด์ไม่ได้แยกจุดนี้""",
mnemonic="""<b>'ค้างในท้อง = Seminoma (S = Stuck)'</b>""",
guide="""AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended 2018); EAU Guidelines on Testicular Cancer 2025; Cryptorchidism and testicular cancer: separating fact from fiction. J Urol 2009""",
variants=[
"""ชาย 20 ปีเพิ่งพบว่าอัณฑะซ้ายค้างใน inguinal canal อัณฑะขวาปกติ → inguinal orchiectomy ข้างซ้าย เพราะเก็บไว้หลังวัยรุ่นไม่ได้ประโยชน์ด้าน fertility แต่เสี่ยงมะเร็ง""",
"""ชาย 28 ปี เคยทำ orchidopexy ตอน 10 ขวบ คลำได้ก้อนแข็งในอัณฑะขวา AFP สูง → nonseminomatous germ cell tumor · radical inguinal orchiectomy""",
"""ชาย 35 ปีมีประวัติ UDT ขวาแก้ตอนเด็ก มาด้วยก้อนในอัณฑะซ้ายที่ลงปกติ → อัณฑะข้างที่ลงปกติก็เสี่ยงเพิ่ม ทำ US + markers แล้ว inguinal orchiectomy"""]
)

# ---------- 48 ----------
mk(Q, 48, [21],
stem="""A 27-year-old man is evaluated for 2 years of infertility. He had bilateral undescended testes that were brought into the scrotum at 6 years of age. Both testes are small and soft, both vasa are palpable, and semen analysis shows severe oligospermia with an elevated serum FSH. Which mechanism best explains his impaired spermatogenesis?""",
opts=["Antisperm antibodies after breach of the blood-testis barrier",
"Germ cell damage from exposure to core body temperature",
"Bilateral vasal obstruction from surgical injury",
"Seminiferous tubule hyalinization from an extra X chromosome",
"Impaired venous drainage from a left varicocele"],
interp="""ชาย 27 ปี bilateral UDT ผ่าตัดตอน 6 ขวบ (ช้า) อัณฑะเล็กนิ่ม oligospermia FSH สูง → primary testicular failure → ถามกลไก ต้องใช้หลักว่าอัณฑะต้องเย็นกว่าแกนกายจึงสร้าง sperm ได้""",
why="""ถุงอัณฑะเย็นกว่าแกนกาย <b>~2–4 °C</b> และ spermatogenesis ไวต่อความร้อน · testis ที่ค้างในท้องหรือขาหนีบสัมผัส<b>อุณหภูมิแกนกาย</b> ทำให้การเปลี่ยน <b>gonocyte → Ad spermatogonia</b> ในขวบปีแรกล้มเหลว และ germ cell ลดลงเรื่อย ๆ ยิ่งค้างนาน → อัณฑะเล็กนิ่ม <b>FSH สูง</b> (Sertoli/ germ cell เสียหาย = primary failure) · นี่คือเหตุผลให้ผ่าตัด<b>เสร็จภายใน 12–18 เดือน</b> ผ่าตอน 6 ขวบจึงช้าเกิน · EAU 2025: bilateral ไม่รักษา oligospermia 100% azoospermia 75% · รักษาแล้ว 75% และ 42% · unilateral fertility ลดแต่ paternity ใกล้คนทั่วไป · บางส่วนมาจาก testicular dysgenesis แต่กำเนิด แม้ผ่าเร็วก็ยังเสี่ยงได้ถึง ~25% · สไลด์หน้า 21 ลายมือไฟล์ 78 <b>"∵ core temp. สูงไป → อัณฑะเลยต้องออกมาอยู่นอกช่องท้อง"</b>""",
wrong={
"A":"""Antisperm antibodies เกิดเมื่อ blood–testis barrier ถูกทำลาย เช่น vasectomy การบาดเจ็บ torsion — มักให้ FSH ปกติ อัณฑะขนาดปกติ sperm จับกลุ่มเคลื่อนไหวน้อย ไม่ใช่กลไกหลักของ UDT · จะถูกถ้าชาย 38 ปีหลังผ่าตัดต่อหมันชายที่ท่อเปิดดีแล้ว sperm จับกลุ่มกัน และ MAR test บวก""",
"C":"""Vas ถูกบาดเจ็บระหว่าง herniotomy หรือ orchidopexy ทำให้ obstructive azoospermia ได้ — แต่ obstruction ให้ FSH ปกติและอัณฑะขนาดปกติ ไม่ใช่อัณฑะเล็กนิ่ม FSH สูง · จะถูกถ้าชาย 30 ปีเคยผ่าไส้เลื่อนขาหนีบทั้งสองข้างตอนเด็ก อัณฑะขนาดปกติ azoospermia FSH ปกติ""",
"D":"""Klinefelter (47,XXY) ทำให้ seminiferous tubule เป็น hyalinization อัณฑะเล็ก<b>แข็ง</b> azoospermia FSH/ LH สูง testosterone ต่ำ ตัวสูง เต้านมโต — ไม่เกี่ยวกับประวัติ UDT · จะถูกถ้าชาย 30 ปีรูปร่างสูง เต้านมโต อัณฑะเล็กแข็งราว 2–3 mL azoospermia และ testosterone ต่ำ""",
"E":"""Varicocele ทำให้เลือดดำคั่ง อุณหภูมิอัณฑะสูงขึ้น พบซ้ายมากกว่าเพราะ testicular vein เทเข้า renal vein — แต่ตรวจไม่พบหลอดเลือดขดในถุง · จะถูกถ้าชาย 25 ปีมีบุตรยาก ยืนแล้วคลำได้ bag of worms ที่ถุงซ้าย อัณฑะซ้ายเล็กกว่าขวา semen เป็น oligoasthenozoospermia"""},
trap="""เห็นประวัติผ่าตัดขาหนีบแล้วคิดว่าท่อนำอสุจิถูกตัด — obstruction ให้ FSH ปกติและอัณฑะขนาดปกติ · อัณฑะเล็กนิ่ม + FSH สูง = germ cell เสียหายจาก UDT ที่แก้ช้า กลไกหลักคือความร้อน""",
summary=[
"""Infertility ใน UDT = <b>germ cell เสียหายจากอุณหภูมิแกนกาย</b> (ถุงอัณฑะเย็นกว่า ~2–4 °C)""",
"""Gonocyte → Ad spermatogonia ในขวบปีแรกถูกรบกวน · ยิ่งค้างนาน germ cell ยิ่งลด → ผ่าตัดให้เสร็จภายใน 18 เดือน""",
"""Bilateral ไม่รักษา: oligospermia 100% azoospermia 75% · รักษาแล้ว 75% และ 42% (EAU 2025)""",
"""Unilateral: fertility ลดแต่ paternity ใกล้คนทั่วไป · bilateral: paternity ลดชัด""",
"""แยก: obstruction = FSH ปกติ อัณฑะปกติ · Klinefelter = อัณฑะเล็กแข็ง FSH/ LH สูง T ต่ำ""",
"""Torsion ใน UDT: ไม่มีการยึดตรึงตามปกติจึงบิดง่าย · อาการ = ก้อนเจ็บที่ขาหนีบ + ถุงว่างข้างนั้น"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลายมือไฟล์ 78 และ 79 ที่สไลด์หน้า 21 อธิบาย Infertility ว่าเพราะอุณหภูมิสูงเกิน ตรงกับ EAU/ESPU 2025 · ข้อเสริม: guideline ระบุว่ามี testicular dysgenesis แต่กำเนิดร่วมด้วย แม้ผ่าเร็วก็ยังเสี่ยง infertility ได้ถึง ~25% ความร้อนจึงเป็นกลไกหลักที่แก้ได้ ไม่ใช่กลไกเดียว""",
mnemonic="""<b>'อัณฑะต้องเย็น — ร้อนนาน sperm หาย (Heat kills germ cells)'</b>""",
guide=G_UDT,
variants=[
"""ชาย 30 ปีมีประวัติ UDT ข้างเดียวผ่าตัดตอน 1 ขวบ มีลูกแล้ว 2 คน → unilateral UDT ที่แก้เร็วมี paternity ใกล้คนทั่วไป""",
"""เด็กชาย 2 ปีอัณฑะขวาค้างใน canal ไม่เคยรักษา มาด้วยก้อนแข็งเจ็บที่ขาหนีบขวาและอาเจียน → torsion ของ UDT ผ่าตัดด่วน""",
"""เด็กชาย 1 ปี bilateral UDT ทำ orchidopexy สองข้าง → EAU อาจพิจารณา GnRH เสริมหลังผ่าตัดเพื่อหวังเพิ่ม fertility index"""]
)

# ---------- 49 ----------
mk(Q, 49, [22],
stem="""A 12-month-old boy's left testis is palpable in the inguinal canal but cannot reach the scrotum. Which operation is indicated?""",
opts=["Diagnostic laparoscopy","Inguinal orchiectomy","Two-stage Fowler-Stephens orchidopexy","Inguinal orchidopexy","High ligation of the hernia sac alone"],
interp="""เด็กชาย 12 เดือน (อยู่ในช่วงผ่าตัด 6–18 เดือน) testis คลำได้ใน inguinal canal ดึงลงถุงไม่ได้ = palpable true UDT → ถามชนิดการผ่าตัด ต้องใช้หลัก palpable → inguinal/ scrotal orchidopexy""",
why="""<b>Palpable UDT</b> รู้ตำแหน่งแล้ว ไม่ต้องส่องกล้องหา → <b>inguinal orchidopexy</b> เป็นมาตรฐาน: ลงแผลขาหนีบ เลาะ testis และ cord ตัด gubernaculum และ cremaster · แยกและผูก <b>patent processus vaginalis</b> ให้สูง (พบเกือบทุกราย เพราะถุงไส้เลื่อนดึงรั้ง cord ไว้) · เลาะ retroperitoneum ให้ cord ยาวพอ · ทำ <b>subdartos pouch</b> ในถุงแล้วตรึง testis <b>โดยไม่ตึง</b> · EAU 2025: วางถุงสำเร็จถึง ~92% · atrophy หลัง primary orchidopexy ~2% · testis ต่ำใกล้คอถุงทำ <b>scrotal (Bianchi) orchidopexy</b> แผลเดียวได้ แต่ ~20% ต้องเปิดขาหนีบเพิ่มเพื่อจัดการ PPV · เวลา: เริ่ม 6 เดือน (corrected) เสร็จภายใน 18 เดือน · สไลด์หน้า 22 <b>"Palpable UDT – Inguinal/Scrotal orchidopexy"</b> และลายมือไฟล์ 78 <b>"ดึงอัณฑะมา fix"</b>""",
wrong={
"A":"""Diagnostic laparoscopy ใช้หา testis ที่คลำไม่ได้แม้ตรวจใต้ยาสลบ — testis ที่คลำได้ใน canal รู้ตำแหน่งแล้ว ส่องกล้องไม่เพิ่มข้อมูล · จะถูกถ้าเด็กชาย 1 ปีที่อัณฑะซ้ายคลำไม่ได้ทั้งในคลินิกและใต้ยาสลบ องคชาตและอัณฑะขวาปกติ""",
"B":"""Orchiectomy ใช้เมื่อ testis ไม่คุ้มเก็บ: หลังวัยรุ่นที่อีกข้างปกติ (หมดประโยชน์ด้าน fertility แต่เสี่ยงมะเร็ง) หรือ testis ฝ่อ/ dysmorphic มาก — เด็ก 1 ปี testis ปกติต้องเก็บไว้ · จะถูกถ้าชาย 22 ปีเพิ่งพบอัณฑะซ้ายค้างใน inguinal canal อัณฑะขวาปกติ""",
"C":"""Fowler–Stephens ตัด testicular vessels ให้ testis อาศัยเลือดจาก deferential artery แล้วค่อยดึงลงในอีก ~6 เดือน ใช้กับ intra-abdominal testis ที่ vessels สั้น — testis ใน canal ไม่ต้องเสี่ยง atrophy ขนาดนั้น · จะถูกถ้าเด็กชาย 1 ปีส่องกล้องพบ testis อยู่สูงในท้อง vessels สั้นดึงไม่ถึงถุง""",
"E":"""ผูกถุงไส้เลื่อนอย่างเดียว (herniotomy) แก้ PPV แต่ปล่อย testis ค้างใน canal ต่อ เสี่ยง infertility มะเร็ง และ torsion · การผูก PPV เป็นเพียงขั้นหนึ่งของ orchidopexy · จะถูกถ้าเด็กชาย 1 ปีมีก้อนขาหนีบซ้ายเป็น ๆ หาย ๆ อัณฑะทั้งสองข้างอยู่ในถุงปกติ"""},
trap="""คิดว่า UDT ทุกรายต้องส่องกล้องก่อน หรือเห็น PPV แล้วผูกถุงอย่างเดียว — ส่องกล้องใช้กับ nonpalpable · palpable ใน canal → inguinal orchidopexy ซึ่งรวมการผูก PPV และตรึง testis ในถุงในแผลเดียว""",
summary=[
"""<b>Palpable UDT → inguinal (หรือ scrotal) orchidopexy</b> · nonpalpable → diagnostic laparoscopy""",
"""ขั้นตอน: เลาะ cord → แยกผูก PPV สูง → เลาะ retroperitoneum → subdartos pouch → ตรึงโดยไม่ตึง""",
"""Scrotal (Bianchi) orchidopexy: testis ต่ำใกล้คอถุง · ~20% ต้องเปิดขาหนีบเพิ่ม""",
"""ผล: วางถุงสำเร็จ ~92% · atrophy หลัง primary orchidopexy ~2%""",
"""เวลา: เริ่ม 6 เดือน (corrected) เสร็จภายใน 18 เดือน""",
"""Orchiectomy: หลังวัยรุ่นที่อีกข้างปกติ หรือ testis ฝ่อ/ dysmorphic"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 22 ให้ Palpable UDT → Inguinal/Scrotal orchidopexy ลายมือไฟล์ 79 เติมว่าขึ้นกับ location ตรงกับ AUA 2014 (amended 2018) ที่ให้ scrotal หรือ inguinal orchidopexy ใน palpable testis ก่อนวัยรุ่น และ EAU/ESPU 2025 · testis ใน canal ที่ดึงลงไม่ได้ทาง inguinal เป็นมาตรฐาน""",
mnemonic="""<b>'คลำได้ = เปิดขาหนีบดึงลงตรึง · คลำไม่ได้ = ส่องกล้อง'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 10 เดือน testis ขวาอยู่ใต้ external ring ดึงลงถึงคอถุงได้แต่ไม่ค้าง → scrotal (Bianchi) orchidopexy แผลเดียว""",
"""ระหว่าง inguinal orchidopexy พบ testis เล็กมาก ฝ่อ vessels บาง อีกข้างปกติ → orchiectomy ข้างนั้น""",
"""เด็กชาย 15 เดือน หลัง inguinal orchidopexy 6 เดือน testis ขึ้นไปค้างที่ขาหนีบอีก → redo orchidopexy (เลาะพังผืดเดิม)"""]
)

# ---------- 50 ----------
mk(Q, 50, [22, 23],
stem="""A 13-month-old boy has a right testis that has been nonpalpable on repeated clinic examinations; the left testis and phallus are normal. Under general anesthesia, the right testis remains nonpalpable. Which procedure should be performed first?""",
opts=["Diagnostic laparoscopy","High scrotal orchidopexy","Right inguinal orchiectomy","Two-stage Fowler-Stephens orchidopexy","Scrotal fixation of the left testis"],
interp="""เด็กชาย 13 เดือน อัณฑะขวาคลำไม่ได้ทั้งในคลินิกและใต้ยาสลบ genitalia ปกติ → nonpalpable UDT → ถามหัตถการแรก ต้องใช้หลักว่าต้องรู้ก่อนว่ามี testis ไหมและอยู่ไหน = diagnostic laparoscopy""",
why="""ใน <b>nonpalpable UDT</b> หลัง EUA ยังคลำไม่ได้ <b>diagnostic laparoscopy</b> เป็นวิธีมาตรฐานเพราะเห็น internal ring, vas และ testicular vessels โดยตรง และ<b>รักษาต่อได้ในการดมยาครั้งเดียว</b> · EAU 2025 ผลที่พบและการจัดการ: (1) vas + vessels เข้า internal ring ~40% → explore ขาหนีบหรือถุง ถ้า testis ดีทำ orchidopexy ถ้าเป็น nubbin ตัดทิ้ง · (2) intra-abdominal ~40% → ใกล้ ring ทำ <b>laparoscopic orchidopexy single-stage</b> ถ้าสูงและ vessels สั้นทำ <b>Fowler–Stephens</b> (atrophy one-stage ~28% · two-stage ~8%) · (3) peeping ~10% → orchidopexy · (4) vessels ปลายตันเหนือ ring ~10% = vanishing testis → จบ · testis ฝ่อหรือ dysmorphic ที่อีกข้างปกติ → orchiectomy · สไลด์หน้า 22 <b>"Laparoscopic diagnosis with possible orchidopexy or orchiectomy"</b> และหน้า 23 ลายมือไฟล์ 79 <b>"Lap: single/two-stage."</b>""",
wrong={
"B":"""Scrotal (Bianchi) orchidopexy ทำผ่านแผลที่ถุงเมื่อคลำได้ testis ต่ำใกล้คอถุง — testis ที่ไม่รู้ตำแหน่งดึงจากแผลถุงไม่ได้ · จะถูกถ้าเด็กชาย 1 ปีคลำได้ testis ขวาใต้ external ring ดึงลงถึงคอถุงแต่ไม่ค้าง""",
"C":"""ตัดอัณฑะก่อนรู้ตำแหน่งและสภาพเป็นการข้ามขั้น · orchiectomy ใช้เมื่อเห็นแล้วว่า testis ฝ่อ dysmorphic หรือผู้ป่วยพ้นวัยรุ่นและอีกข้างปกติ · จะถูกถ้าวัยรุ่นชาย 17 ปีเพิ่งพบอัณฑะขวาเล็กนิ่มค้างใน inguinal canal อัณฑะซ้ายปกติ""",
"D":"""Two-stage Fowler–Stephens ตัดสินใจหลังส่องกล้องเห็นแล้วว่า testis อยู่สูงในท้องและ vessels สั้น — ทำก่อนรู้ว่ามี testis ไหมไม่ได้ · จะถูกถ้าเด็กชาย 14 เดือน ส่องกล้องพบ testis ขวาอยู่ในท้องห่าง internal ring หลายเซนติเมตร ลองดึงแล้ว vessels ไม่ถึงถุง""",
"E":"""ตรึงอัณฑะข้างปกติ (contralateral fixation) ใช้ป้องกันการบิดของข้างที่เหลือ เช่นหลัง torsion — ไม่ได้ตอบคำถามว่าอัณฑะขวาอยู่ไหน · จะถูกถ้าเด็กชาย 14 ปีปวดถุงอัณฑะซ้ายเป็นพัก ๆ แล้วหายเอง ตรวจพบ testis วางแนวนอน (intermittent torsion) นัดตรึงแบบ elective"""},
trap="""ข้ามไปเลือกการผ่าตัดเฉพาะ (Fowler–Stephens หรือ orchiectomy) ทั้งที่ยังไม่รู้ว่ามี testis หรือไม่และอยู่ไหน — ทุกทางเลือกขึ้นกับสิ่งที่เห็นในกล้อง จึงต้อง diagnostic laparoscopy ก่อน""",
summary=[
"""<b>Nonpalpable UDT</b> (หลัง EUA ยังคลำไม่ได้) → <b>diagnostic laparoscopy ก่อน</b> แล้วรักษาต่อในครั้งเดียว""",
"""Vas + vessels เข้า ring (~40%) → explore ขาหนีบ: testis ดีทำ orchidopexy · nubbin ตัดทิ้ง""",
"""Intra-abdominal (~40%): ใกล้ ring → lap orchidopexy single-stage · สูง vessels สั้น → Fowler–Stephens""",
"""Atrophy: primary ~2% · Fowler–Stephens one-stage ~28% · two-stage ~8% (EAU 2025)""",
"""Vessels ปลายตันเหนือ ring (~10%) = vanishing testis → ยุติ · peeping (~10%) → orchidopexy""",
"""Orchiectomy: testis ฝ่อ/ dysmorphic หรือหลังวัยรุ่นที่อีกข้างปกติ"""],
opinion="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 22 ให้ Laparoscopic diagnosis with possible orchidopexy or orchiectomy ภาพหน้า 23 แสดง vas + vessels และ intra-abdominal testis และลายมือไฟล์ 79 เขียน non-palpable → ทำ lap diag ตรงกับ EAU/ESPU 2025 · AUA 2014 (amended 2018) ยอมรับทั้ง laparoscopy และ inguinal exploration แต่ไม่มีช้อยหลังนี้ จึงไม่ขัดคำตอบ""",
mnemonic="""<b>'คลำไม่ได้ → ส่องก่อน แล้วค่อยเลือก: ดึงลง · 2 จังหวะ · ตัด · หรือจบ'</b>""",
guide=G_UDT,
variants=[
"""เด็กชาย 1 ปีส่องกล้องพบ vas และ vessels ปลายตันเหนือ internal ring → vanishing testis ยุติการผ่าตัด ไม่ต้อง explore ขาหนีบ""",
"""เด็กชาย 15 เดือนส่องกล้องพบ testis เล็กมากรูปร่างผิดปกติในท้อง อัณฑะซ้ายปกติ → laparoscopic orchiectomy""",
"""เด็กชาย 1 ปีส่องกล้องพบ testis โผล่ที่ internal ring เข้าออกได้ (peeping) → laparoscopic หรือ inguinal orchidopexy"""]
)

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (rv29b · 8 ธ.ค. 2026) — ทับค่าหลัง mk · รันซ้ำได้ =====
def _fx(n, **kw):
    q = Q[str(n)]
    for k, v in kw.items():
        if k.startswith('w_'): q['wrong'][k[2:]] = v
        else: q[k] = v
def _r(n, field, old, new):
    q = Q[str(n)]
    if field.startswith('w_'):
        c = field[2:]; assert old in q['wrong'][c], (n, field, old); q['wrong'][c] = q['wrong'][c].replace(old, new)
    else:
        assert old in q[field], (n, field, old); q[field] = q[field].replace(old, new)
def _v(n, i, new):
    Q[str(n)]['variants'][i] = new

# 41 — quote ไม่รวมสองท่อน (Ectopic … 6. Perineal) + ตัดความยาว
_r(41, 'why', 'สไลด์หน้า 20 จัด <b>"Ectopic … 6. Perineal"</b>', 'สไลด์หน้า 20 จัด <b>"6. Perineal"</b> ไว้ใต้ Ectopic')
_fx(41, interp="ถุงอัณฑะซ้ายว่างตั้งแต่เกิด คลำได้ testis ขนาดปกติที่ perineum ดันลงถุงไม่ได้ = อยู่นอกเส้นทางเคลื่อนลงปกติ → ถามการจำแนกพร้อมกลไก ต้องแยก true UDT (ค้างบนเส้นทาง) กับ ectopic (gubernaculum พาไปผิด)",
    w_A="Retractile testis ลงถุงแล้วแต่ cremasteric reflex ดึงขึ้นตามแนว canal ดึงลงถุงได้และค้างอยู่ — reflex ไม่พา testis ไป perineum · จะถูกถ้าเด็กชาย 4 ปีถุงว่างเวลาตกใจ คลำได้ testis ที่ขาหนีบ ดึงลงถุงได้และค้างอยู่หลังปล่อยมือ",
    w_D="Ascending (acquired) testis เคยอยู่ในถุงแล้วขึ้นไปค้างที่ขาหนีบในวัยเรียน เพราะ cord ยาวไม่ทันการโต — ถุงว่างตั้งแต่เกิดและอยู่ perineum จึงไม่ใช่ · จะถูกถ้าเด็กชาย 8 ปีที่ตอน 2 ขวบอัณฑะอยู่ในถุง ตอนนี้พบที่ขาหนีบดึงลงไม่ได้")
_fx(42, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 20 แบ่งตำแหน่ง 1–3 เป็น undescended และ 4–7 เป็น ectopic ลายมือไฟล์ 79 กำกับ true/ectopic ตรงกับ EAU/ESPU 2025 · ลายมือไฟล์ 79 เขียน rare คลุมเฉพาะข้อ 5–7 ส่วน superficial pouch เป็น ectopic ที่พบบ่อยที่สุด",
    w_A="Superficial inguinal pouch ใต้ Scarpa's fascia เหนือ external ring — testis ผ่าน ring แล้วเบี่ยงขึ้น จึงเป็น<b>ectopic ที่พบบ่อยที่สุด</b> · ไม่มีสถานการณ์ใดที่ตำแหน่งนี้อยู่บนเส้นทางลงปกติ เพราะอยู่นอกแนว external ring → scrotum เสมอ",
    w_C="Femoral ectopic testis อยู่ต้นขาด้านในใต้ inguinal ligament พบน้อยมาก ต้องแยกจาก femoral hernia · ไม่มีสถานการณ์ใดที่ femoral triangle อยู่บนเส้นทางลงปกติ เพราะอยู่ใต้ inguinal ligament นอกแนว internal ring → scrotum",
    w_E="Transverse testicular ectopia: testis ทั้งสองลงช่อง inguinal ข้างเดียวกันไปอยู่ถุงเดียว มักมี inguinal hernia ± PMDS · ไม่มีสถานการณ์ใดที่ถุงฝั่งตรงข้ามเป็นเส้นทางลงปกติ เพราะ testis ต้องลงถุงฝั่งเดียวกัน")
_fx(43, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 21 ให้ Diagnosis ด้วย History and Physical Examination และลายมือไฟล์ 79 เขียน 'when relax' กับ 'PE ขณะ relax.' ตรงกับ AUA 2014 (amended 2018) และ EAU/ESPU 2025 ที่แนะนำท่า frog-leg หรือขัดสมาธิ",
    w_A="ท่า squatting (baseball catcher) ลดแรง cremaster และเพิ่มแรงดันในท้องดัน testis ลง ใช้ในเด็กโตที่ร่วมมือ — ทารก 9 เดือนยังนั่งยองค้างไม่ได้ · จะถูกถ้าเด็กชาย 6 ปีที่ร่วมมือดี นอนตรวจคลำอัณฑะขวาไม่ชัด ให้นั่งยองแล้วคลำได้ที่ขาหนีบ",
    w_B="การบีบถุงอัณฑะก่อนกระตุ้น cremasteric reflex ให้ testis หนีขึ้นยิ่งคลำไม่เจอ ลำดับที่ถูกคือรีดจากขาหนีบลงหาถุง · ไม่มีสถานการณ์ใดที่การบีบถุงแรง ๆ ก่อนคลำขาหนีบช่วยหา testis ได้แม่นขึ้น เพราะทั้งเจ็บและกระตุ้น reflex ทุกวัย",
    w_D="Examination under anesthesia ตัด cremaster และความเกร็งได้จริง และ AUA ให้ทำก่อนผ่าตัด nonpalpable testis ทุกราย — แต่ไม่ใช่สิ่งแรกเมื่อสภาพการตรวจยังไม่เหมาะ · จะถูกถ้าเด็กชาย 1 ปีที่ตรวจในห้องอุ่นขณะสงบหลายครั้งแล้วยังคลำไม่ได้")
_fx(44, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 21 ให้ประเมิน Normal male external genitalia ลายมือไฟล์ 79 สรุป bilat + ambiguous → karyotype และวงเล็บ XX ไว้ ตรงกับ AUA 2014 (amended 2018) ที่ให้ประเมิน DSD ทันทีเมื่อคลำอัณฑะไม่ได้ทั้งสองข้าง",
    w_A="รอตรวจซ้ำถึง 6 เดือนใช้กับ UDT ที่ genitalia ปกติ เพราะยังลงเองได้ — hypospadias + gonad คลำไม่ได้สองข้างต้องแยก CAH ทันที · จะถูกถ้าทารกชายครบกำหนดอายุ 2 เดือน อัณฑะขวาคลำได้ที่ขาหนีบ อัณฑะซ้ายและองคชาตปกติ",
    w_B="Diagnostic laparoscopy ใช้กับ nonpalpable testis ในเด็กที่ยืนยันแล้วว่าเป็นชาย genitalia ปกติ — ทำก่อนรู้ karyotype อาจผ่าเจอ ovary · จะถูกถ้าเด็กชาย 7 เดือน องคชาตปกติ อัณฑะซ้ายปกติ อัณฑะขวาคลำไม่ได้ทั้งในคลินิกและใต้ยาสลบ",
    w_C="hCG stimulation test ดูว่ามีเนื้ออัณฑะทำงานไหมใน bilateral nonpalpable ที่ยืนยัน 46,XY และตัด CAH แล้ว — ทำก่อน karyotype คือข้ามขั้น · จะถูกถ้าเด็กชาย 46,XY อายุ 6 เดือน องคชาตปกติ คลำอัณฑะไม่ได้ทั้งสองข้าง AMH ตรวจไม่พบ",
    w_D="US หา testis มี sensitivity ~45% specificity ~78% และ AUA ไม่แนะนำก่อน refer — ใน DSD ใช้ US หา uterus แต่ไม่ใช่ขั้นตัดสิน · จะถูกถ้าทารกชาย 1 เดือนถุงอัณฑะบวม ส่องไฟไม่ชัด แยก hydrocele กับ inguinal hernia ไม่ได้")
# 45 — WB/WD/var3 เคส DSD ซ้ำกันสามที่ → เปลี่ยน WB และ var3
_r(45, 'why', '(บางรายคลำได้เมื่อหมด cremaster)', '(บางรายคลำได้)')
_fx(45, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับ AUA 2014 (amended 2018) และ EAU/ESPU 2025 · จุดต่าง: สไลด์หน้า 21 ยังให้ US เป็น adjunct และลายมือไฟล์ 79 'KCMH ทำหมด เผื่อไว้' เป็นแนวปฏิบัติท้องถิ่น ไม่ใช่ guideline · ลายมือไฟล์ 79 เองก็เขียนว่า textbook ไม่จำเป็น",
    w_B="MRI ต้อง sedation จับ intra-abdominal testis ได้ราวครึ่งเดียว ผลลบไม่ตัดอัณฑะในท้อง จึงไม่ช่วยตัดสินใจ · จะถูกถ้าเด็ก 2 ปีมีก้อนในท้องที่ US สงสัย neuroblastoma ต้องดูการลุกลามก่อนวางแผนผ่าตัด",
    w_E="US ที่ไม่เห็น testis ไม่ได้แปลว่าไม่มี — ~50% ของ nonpalpable testis อยู่ในท้องหรือ peeping · ไม่มีสถานการณ์ใดที่ US ลบอย่างเดียวพอยืนยัน absent testis เพราะต้องเห็น vas และ vessels ปลายตันจากการผ่าตัด")
_v(45, 2, "วัยรุ่นชาย 16 ปีอัณฑะขวาคลำไม่ได้มาตลอด อีกข้างปกติ → ไม่ต้อง imaging ส่องกล้อง ถ้าพบอัณฑะในท้องให้ตัดออก")
_fx(46, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 21 ใส่ MRI ใต้ Investigation โดยไม่บอกข้อจำกัด แต่ลายมือไฟล์ 78 ('ไม่ค่อยทำ ∵ เด็กต้องดมยาสลบ') และไฟล์ 79 ('ไม่ทำ@KCMH' กับ 'ต้อง GA') ให้เหตุผลเรื่องดมยา · AUA 2014 เพิ่มว่า imaging แทบไม่เปลี่ยนการจัดการ",
    w_B="Spontaneous descent ส่วนใหญ่เกิดใน 3 เดือนแรก หลัง 6 เดือน (corrected) แทบไม่เกิด — เด็ก 10 เดือนพ้นช่วงนั้นแล้ว · จะถูกถ้าทารกชายครบกำหนดอายุ 6 สัปดาห์ อัณฑะซ้ายคลำไม่ได้ genitalia ปกติ พ่อแม่ขอ MRI",
    w_C="การตรวจร่างกายบอกตำแหน่งได้เฉพาะ testis ที่คลำได้ — อัณฑะซ้ายในโจทย์คลำไม่ได้ · จะถูกถ้าเด็กชาย 1 ปีคลำ testis ซ้ายได้ชัดใน inguinal canal พ่อแม่ขอ MRI ก่อนผ่า → ไม่จำเป็นเพราะรู้ตำแหน่งแล้ว ทำ inguinal orchidopexy ได้เลย",
    w_D="AUA ไม่แนะนำ hCG หรือ GnRH เพื่อให้อัณฑะลง เพราะสำเร็จเพียง ~20% และขึ้นกลับได้อีก · ไม่มีสถานการณ์ใดที่ต้องลองฮอร์โมนก่อนจึงจะทำ imaging เพราะฮอร์โมนไม่ใช่ขั้นบังคับก่อนการตรวจใด")
_v(46, 0, "เด็กชาย 18 เดือน 46,XY คลำอัณฑะไม่ได้ทั้งสองข้าง AMH ตรวจไม่พบ FSH สูง → bilateral anorchia ผลเลือดช่วยตัดสินใจได้มากกว่า imaging")
_fx(47, opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 21 เขียน seminomas are the most common type ในวัย 3rd–4th decades และลายมือไฟล์ 79 เน้น esp. intraabdominal ตรงกับ AUA 2014 · ข้อเสริม: หลัง orchidopexy มะเร็งเป็น nonseminoma มากกว่า สไลด์ไม่ได้แยก",
    w_A="Embryonal carcinoma เป็นส่วนหลักของ mixed NSGCT ขึ้นได้ทั้ง AFP และ β-hCG เด่นในอัณฑะที่ orchidopexy แล้ว — ในท้องที่ไม่เคยแก้ + AFP ปกติ = seminoma · จะถูกถ้าชาย 26 ปีก้อนอัณฑะโตเร็ว พยาธิเป็นแผ่นเซลล์ดั้งเดิมมี necrosis",
    w_D="Leydig cell tumor เป็น sex cord–stromal tumor ไม่สัมพันธ์กับ UDT สร้าง androgen หรือ estrogen → precocious puberty หรือ gynecomastia · จะถูกถ้าเด็กชาย 7 ปีมีขนหัวหน่าว เสียงแตก คลำได้ก้อนเล็กในอัณฑะ testosterone สูง LH ต่ำ")
_v(47, 0, "ชาย 20 ปีเพิ่งพบอัณฑะซ้ายค้างใน inguinal canal อัณฑะขวาปกติ → inguinal orchiectomy เพราะหลังวัยรุ่นไม่ช่วย fertility แต่เสี่ยงมะเร็ง")
# 48 — ตัวเลข 25% ให้ตรง EAU · summary bullet torsion ซ้ำ variant 2 → ตัด
_r(48, 'why', 'บางส่วนมาจาก testicular dysgenesis แต่กำเนิด แม้ผ่าเร็วก็ยังเสี่ยงได้ถึง ~25%', 'บางส่วนมาจาก testicular dysgenesis แต่กำเนิด (EAU: UDT ที่ไม่ใช่ syndromic เสี่ยง infertility ได้ถึง ~25%)')
_fx(48, opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลายมือไฟล์ 78 และ 79 ที่สไลด์หน้า 21 อธิบาย Infertility ว่าอุณหภูมิสูงเกิน ตรงกับ EAU/ESPU 2025 · ข้อเสริม: guideline ระบุ testicular dysgenesis แต่กำเนิดร่วมด้วย ความร้อนจึงเป็นกลไกหลักที่แก้ได้ ไม่ใช่กลไกเดียว",
    w_A="Antisperm antibodies เกิดเมื่อ blood–testis barrier ถูกทำลาย เช่น vasectomy บาดเจ็บ — FSH และขนาดอัณฑะปกติ sperm จับกลุ่ม ไม่ใช่กลไกของ UDT · จะถูกถ้าชาย 38 ปีหลังต่อหมันชายที่ท่อเปิดดีแล้ว sperm จับกลุ่มกัน MAR test บวก",
    w_C="Vas บาดเจ็บระหว่าง herniotomy หรือ orchidopexy ทำให้ obstructive azoospermia ได้ — แต่ obstruction ให้ FSH ปกติและอัณฑะขนาดปกติ · จะถูกถ้าชาย 30 ปีเคยผ่าไส้เลื่อนขาหนีบทั้งสองข้างตอนเด็ก อัณฑะขนาดปกติ azoospermia FSH ปกติ",
    w_D="Klinefelter (47,XXY) ทำให้ seminiferous tubule hyalinization อัณฑะเล็ก<b>แข็ง</b> azoospermia FSH/LH สูง testosterone ต่ำ — ไม่เกี่ยวกับ UDT · จะถูกถ้าชาย 30 ปีรูปร่างสูง เต้านมโต อัณฑะเล็กแข็งราว 2–3 mL azoospermia testosterone ต่ำ",
    w_E="Varicocele ทำให้เลือดดำคั่ง อุณหภูมิอัณฑะสูงขึ้น พบซ้ายมากกว่าเพราะ testicular vein เทเข้า renal vein — แต่ตรวจไม่พบหลอดเลือดขดในถุง · จะถูกถ้าชาย 25 ปีมีบุตรยาก ยืนแล้วคลำได้ bag of worms ที่ถุงซ้าย อัณฑะซ้ายเล็กกว่าขวา")
Q['48']['summary'] = Q['48']['summary'][:5]
# 49 — variants 1–2 ซ้ำ summary → เปลี่ยน
_fx(49, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 22 ให้ Palpable UDT → Inguinal/Scrotal orchidopexy ลายมือไฟล์ 79 เติมว่าขึ้นกับ location ตรงกับ AUA 2014 (amended 2018) และ EAU/ESPU 2025 · testis ใน canal ที่ดึงลงไม่ได้ ใช้ทาง inguinal เป็นมาตรฐาน",
    w_B="Orchiectomy ใช้เมื่อ testis ไม่คุ้มเก็บ: หลังวัยรุ่นที่อีกข้างปกติ หรือ testis ฝ่อ/dysmorphic มาก — เด็ก 1 ปี testis ปกติต้องเก็บไว้ · จะถูกถ้าชาย 22 ปีเพิ่งพบอัณฑะซ้ายค้างใน inguinal canal อัณฑะขวาปกติ",
    w_C="Fowler–Stephens ตัด testicular vessels ให้ testis อาศัย deferential artery ใช้กับ intra-abdominal testis ที่ vessels สั้น — testis ใน canal ไม่ต้องเสี่ยง · จะถูกถ้าเด็กชาย 1 ปีส่องกล้องพบ testis สูงในท้อง vessels สั้นดึงไม่ถึง",
    w_E="ผูกถุงไส้เลื่อนอย่างเดียวแก้ PPV แต่ปล่อย testis ค้างใน canal ต่อ เสี่ยง infertility มะเร็ง และ torsion · จะถูกถ้าเด็กชาย 1 ปีมีก้อนขาหนีบซ้ายเป็น ๆ หาย ๆ อัณฑะทั้งสองข้างอยู่ในถุงปกติ")
_v(49, 0, "เด็กชาย 9 เดือน คลำได้ testis ใน canal ทั้งสองข้าง → bilateral inguinal orchidopexy ในครั้งเดียวกันหรือแยกครั้ง")
_v(49, 1, "ระหว่าง inguinal orchidopexy เลาะ retroperitoneum แล้ว vessels ยังสั้น → Prentiss maneuver พา testis ผ่านด้าน medial ของ inferior epigastric vessels ให้เส้นทางตรงขึ้น")
# 50 — variants ทั้งสามซ้ำ summary → เปลี่ยน
_r(50, 'why', ' · testis ฝ่อหรือ dysmorphic ที่อีกข้างปกติ → orchiectomy', '')
_fx(50, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 22 ให้ Laparoscopic diagnosis และลายมือไฟล์ 79 หน้า 23 เขียน non-palpable → ทำ lap diag ตรงกับ EAU/ESPU 2025 · AUA 2014 ยอมรับ inguinal exploration ด้วย แต่ไม่มีในช้อย",
    w_D="Two-stage Fowler–Stephens ตัดสินใจหลังส่องกล้องเห็นว่า testis อยู่สูงและ vessels สั้น — ทำก่อนรู้ว่ามี testis ไม่ได้ · จะถูกถ้าเด็กชาย 14 เดือนส่องกล้องพบ testis ขวาในท้องห่าง internal ring หลายเซนติเมตร vessels ดึงไม่ถึงถุง",
    w_E="ตรึงอัณฑะข้างปกติใช้ป้องกันการบิด เช่นหลัง torsion ข้างตรงข้าม — ไม่ได้ตอบว่าอัณฑะขวาอยู่ไหน · จะถูกถ้าเด็กชาย 14 ปีปวดถุงอัณฑะซ้ายเป็นพัก ๆ แล้วหายเอง ตรวจพบ testis ซ้ายวางแนวนอน (intermittent torsion) นัดตรึงแบบ elective",
    variants=["เด็กชาย 1 ปีอัณฑะขวาคลำไม่ได้ อัณฑะซ้ายโตกว่าปกติ (compensatory hypertrophy) → บอกว่าข้างขวาอาจไม่มี แต่ไม่แม่นพอ ยังต้องส่องกล้อง",
              "ส่องกล้องไม่เห็น vas และ vessels ที่ internal ring → ไล่หา vessels ขึ้นไปตาม retroperitoneum ถึงขั้วล่างไตก่อนสรุปว่าไม่มีอัณฑะ",
              "ทารก 3 เดือนอัณฑะขวาคลำไม่ได้ genitalia ปกติ → ยังไม่ส่องกล้อง นัดตรวจซ้ำ ส่งต่อที่ 6 เดือน (corrected)"])

save(Q, OUT)
