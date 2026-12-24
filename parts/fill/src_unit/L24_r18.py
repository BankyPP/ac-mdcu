import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r18.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 171, [83],
 stem="A 60-year-old uncircumcised man has multiple painful ulcers on the glans for four days. What is the most likely diagnosis?",
 opts=["Squamous cell carcinoma of the penis","Erythroplasia of Queyrat","Primary syphilis","Genital herpes","Balanitis xerotica obliterans"],
 interp="ชาย 60 ปีไม่ได้ขลิบ มี<b>แผลหลายแผลที่ glans เจ็บ</b> เป็นมาเพียง <b>4 วัน</b> → ถาม dx ที่น่าจะเป็นที่สุด ต้องใช้หลักว่ามะเร็งองคชาตเป็นรอยโรค<b>เรื้อรังไม่เจ็บ</b> ส่วนแผลเจ็บเฉียบพลันคิดถึง infection/STD",
 why="Penile SCC มาด้วย<b>รอยโรคเรื้อรัง ไม่เจ็บ</b> (induration, ulcer, cauliflower-like mass) โตช้าเป็นสัปดาห์–เดือน พบที่ glans 48% prepuce 21% · แผลที่<b>เจ็บและเกิดภายในไม่กี่วัน</b>ชี้ไปทาง<b>การติดเชื้อ/STD</b> · แผล<b>หลายแผล ตื้น เจ็บ</b> มักมี vesicle บนฐานแดงนำมาก่อน = <b>genital herpes</b> (HSV-2 เป็นส่วนใหญ่ HSV-1 พบมากขึ้น) ยืนยันด้วย <b>HSV PCR</b> จากแผล รักษาครั้งแรกด้วย acyclovir/valacyclovir 7–10 วัน · แผลเจ็บอื่นคือ chancroid (ขอบไม่เรียบ ฐานหนอง ต่อม inguinal บวมเจ็บ) ส่วน syphilis, LGV และ SCC มักไม่เจ็บ · ทุกแผลที่องคชาตควรตรวจ syphilis serology และ HIV ร่วม และถ้าแผลไม่หายหลังรักษา 4–6 สัปดาห์ต้อง biopsy เพื่อตัดมะเร็ง · สไลด์หน้า 83 ลายมือ <b>\"ถ้าเจ็บ → infection, STD\"</b>",
 wrong={
  "A":"SCC องคชาตพบในชายสูงอายุไม่ขลิบและที่ glans บ่อยสุดจริง แต่ลักษณะคือ <b>chronic painless lesion</b> โตช้าเป็นเดือน ไม่ใช่แผลเจ็บหลายแผลใน 4 วัน · จะถูกถ้าชาย 65 ปีมี phimosis และก้อนแข็งขรุขระที่ glans ไม่เจ็บ ค่อย ๆ โตมา 4 เดือน",
  "B":"Erythroplasia of Queyrat เป็น carcinoma in situ ลักษณะ<b>แผ่นแดงกำมะหยี่ขอบชัด แผ่นเดียว</b> เรื้อรัง ไม่เจ็บ — ไม่ใช่แผลหลายแผลเจ็บเฉียบพลัน · จะถูกถ้าชาย 55 ปีมีแผ่นแดงมันวาวขอบชัดด้านในหนังหุ้ม ไม่เจ็บ เป็นเกือบปี ชิ้นเนื้อเป็น CIS",
  "C":"Primary syphilis เป็น chancre มัก<b>แผลเดี่ยว ไม่เจ็บ ขอบและฐานแข็ง สะอาด</b> ต่อม inguinal โตไม่เจ็บ — ไม่เข้ากับแผลเจ็บหลายแผล · จะถูกถ้าชาย 25 ปีมีแผลเดี่ยวไม่เจ็บ ฐานแข็งที่ glans 3 สัปดาห์หลังมีเพศสัมพันธ์โดยไม่ป้องกัน",
  "E":"BXO (lichen sclerosus) เป็น<b>แผ่นขาวซีดแข็ง</b>รอบ meatus และหนังหุ้ม ทำให้ phimosis/meatal stenosis เรื้อรัง ไม่ใช่แผลเจ็บเฉียบพลัน · จะถูกถ้าชาย 45 ปีมีแผ่นขาวแข็งรอบรูเปิดท่อปัสสาวะ ปัสสาวะพุ่งเล็กลง หนังหุ้มรูดไม่ลงมาหลายปี"},
 trap="อายุ 60 ไม่ได้ขลิบ + รอยโรคที่ glans (ตำแหน่งที่พบมะเร็งบ่อยสุด) ล่อให้ตอบ SCC — ตัวแยกคือ<b>เจ็บ + เป็นมาไม่กี่วัน + หลายแผล</b> = infection · มะเร็งคือแผลเรื้อรังไม่เจ็บ",
 summary=[
  "แผลองคชาต<b>เจ็บ เฉียบพลัน</b> → infection/STD · <b>เรื้อรัง ไม่เจ็บ</b> → คิดมะเร็ง",
  "Penile SCC: induration · ulcer · cauliflower-like mass · phimosis บังรอยโรค (กลิ่นเหม็น discharge เลือดออก) · glans 48% prepuce 21%",
  "แผลเจ็บ: <b>herpes</b> (หลายแผลตื้น มี vesicle นำ) · chancroid (ฐานหนอง + ต่อม inguinal บวมเจ็บ)",
  "แผลไม่เจ็บ: syphilis chancre (เดี่ยว ฐานแข็ง) · LGV · SCC",
  "Herpes ยืนยันด้วย HSV PCR · acyclovir/valacyclovir 7–10 วัน · ตรวจ syphilis + HIV ร่วม",
  "แผลไม่หายหลังรักษา infection 4–6 สัปดาห์ → biopsy ตัดมะเร็ง"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — แผลหลายแผล เจ็บ เกิดในไม่กี่วัน เข้ากับ genital herpes ตาม CDC STI Guidelines 2021 และลายมือสไลด์หน้า 83 \"ถ้าเจ็บ → infection, STD\" · ข้อระวัง: มะเร็งที่ติดเชื้อซ้ำก็เจ็บได้ ความเจ็บชี้ทางแต่ไม่ตัดมะเร็ง แผลไม่หายต้อง biopsy",
 mnemonic="<b>'Painful = Pathogen · Painless + chronic = Penile cancer'</b>",
 guide="CDC Sexually Transmitted Infections Treatment Guidelines 2021 (MMWR Recomm Rep 2021;70(4)); EAU-ASCO Collaborative Guidelines on Penile Cancer 2023",
 variants=[
  "ชาย 22 ปีแผลเจ็บหลายแผลที่องคชาต ขอบไม่เรียบ ฐานหนอง ต่อม inguinal บวมเจ็บนิ่ม → chancroid",
  "ชาย 40 ปีได้ valacyclovir รักษา herpes แล้ว 6 สัปดาห์ แผลยังไม่หาย ขอบนูนแข็ง → biopsy ตัด SCC",
  "ชาย 30 ปีแผลเจ็บที่องคชาต HSV PCR บวก → ยังต้องตรวจ syphilis serology และ HIV ร่วมเสมอ"])

mk(Q, 172, [84,'s25'],
 stem="A 63-year-old man presents with a painless, indurated, ulcerated lesion on the glans that has enlarged over four months despite topical antifungal cream. The lesion measures 2.5 cm, and no inguinal lymph nodes are palpable. Which is the most appropriate next step to confirm the diagnosis?",
 opts=["Serum squamous cell carcinoma antigen level","Incisional biopsy of the lesion","Doppler ultrasonography of the penis","Fine-needle aspiration of the inguinal region","Oral antibiotics for one month, then reassessment"],
 interp="ชาย 63 ปี แผลแข็ง<b>ไม่เจ็บ</b>ที่ glans โตขึ้นใน 4 เดือน ยาเชื้อราไม่ได้ผล ไม่มีต่อมน้ำเหลืองโต = <b>สงสัย penile cancer</b> → ถามวิธียืนยันการวินิจฉัย ต้องใช้หลักว่าต้องได้พยาธิวิทยาก่อนวางแผนรักษา",
 why="รอยโรคองคชาตเรื้อรัง ไม่เจ็บ แข็ง ไม่ตอบสนองยา ต้องคิดถึง <b>penile cancer</b> ซึ่งกว่า 95% เป็น <b>squamous cell carcinoma</b> · การยืนยันต้องใช้<b>พยาธิวิทยา</b> โดย <b>incisional (หรือ punch) biopsy</b> ที่ลึกพอให้เห็นความลึกการลุกลาม grade และ lymphovascular invasion ซึ่งใช้กำหนด T stage และความเสี่ยงต่อมน้ำเหลืองก่อนวางแผนผ่าตัด · EAU-ASCO 2023 ให้ biopsy ก่อนรักษาเมื่อมะเร็งยังไม่ชัดทางคลินิก หรือเมื่อจะรักษาแบบไม่ผ่าตัด ถ้าผ่าตัดเลยใช้ frozen section ตรวจขอบ · ไม่มี tumor marker ที่ใช้วินิจฉัย และ imaging (US/MRI) ใช้ประเมินการลุกลาม corpora ไม่ได้บอกชนิดเนื้อเยื่อ · ชิ้นเนื้อยังใช้แยก condyloma, Buschke-Löwenstein, leukoplakia, erythroplasia of Queyrat และ BXO · สไลด์หน้า 84 ไฮไลต์ <b>\"Incisional biopsy\"</b> และ <b>\"Squamous cell carcinoma\"</b>",
 wrong={
  "A":"SCC antigen อาจสูงเมื่อกระจายต่อมน้ำเหลือง ใช้ช่วยพยากรณ์/ติดตาม แต่ไวต่ำในระยะต้นและไม่จำเพาะ · ไม่มีสถานการณ์ใดที่ SCC antigen ใช้ยืนยันวินิจฉัยมะเร็งองคชาตแทนชิ้นเนื้อ เพราะการวินิจฉัยมะเร็งต้องอาศัยพยาธิวิทยา",
  "C":"Doppler US ใช้ดูการลุกลาม corpora (T staging) ก่อน organ-sparing ไม่ได้ให้ชนิดเนื้อเยื่อ · จะถูกถ้าชาย 30 ปีองคชาตแข็งค้าง 10 ชั่วโมงไม่เจ็บหลังล้มกระแทก perineum — Doppler ยืนยัน high-flow priapism จาก arteriocavernous fistula",
  "D":"FNA ใช้กับต่อม inguinal ที่<b>คลำได้</b> (cN+) เพื่อ stage ไม่ใช่วินิจฉัยก้อนต้น และในโจทย์คลำต่อมไม่ได้ · จะถูกถ้าชาย 60 ปีเคยทำ partial penectomy จาก SCC แล้วคลำได้ต่อม inguinal แข็ง 2 ซม. ต้องการยืนยันว่าเป็นมะเร็งกระจาย",
  "E":"ให้ยาปฏิชีวนะ 1 เดือนเป็นแนวทางเก่าในชีทสำหรับ<b>ต่อมน้ำเหลืองที่คลำได้</b> ไม่ใช่ก้อนต้น และทำให้วินิจฉัยช้า · ไม่มีสถานการณ์ใดที่การรอผลยาใช้ยืนยันก้อนองคชาตที่สงสัยมะเร็ง เพราะยาไม่ให้ผลพยาธิ และก้อนที่ยุบบางส่วนยังเป็นมะเร็งได้"},
 trap="คนเลือกยาปฏิชีวนะเพราะชีทพูดถึงให้ยา 1 เดือน และแผลอาจดูเหมือนอักเสบ — แต่ชีทใช้กับต่อมน้ำเหลือง ไม่ใช่ก้อนต้น · หลัก: รอยโรคองคชาตเรื้อรังที่ไม่หาย → <b>ตัดชิ้นเนื้อ</b>เสมอ",
 summary=[
  "ยืนยัน penile cancer = <b>incisional/punch biopsy</b> ของรอยโรค → กว่า 95% เป็น <b>SCC</b>",
  "ชิ้นเนื้อต้องลึกพอให้ข้อมูล grade ความลึก LVI → ใช้กำหนด T และความเสี่ยงต่อมน้ำเหลือง",
  "EAU-ASCO 2023: biopsy ก่อนรักษาเมื่อมะเร็งยังไม่ชัด หรือจะรักษาแบบไม่ผ่าตัด · ผ่าตัดเลยใช้ frozen section ตรวจขอบ",
  "US/MRI = ประเมินการลุกลาม corpora ไม่ใช่วินิจฉัยชนิด · ไม่มี tumor marker สำหรับวินิจฉัย",
  "คลำต่อม inguinal ได้ → biopsy/FNA ต่อม · คลำไม่ได้แต่เสี่ยงสูง (≥pT1b) → DSNB หรือ modified ILND",
  "DDx ที่ชิ้นเนื้อแยก: condyloma · Buschke-Löwenstein · leukoplakia · erythroplasia of Queyrat/Bowen · BXO"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 84 และ EAU-ASCO 2023 ให้ยืนยันด้วยพยาธิวิทยาก่อนรักษา · จุดต่าง: ชีทหน้า 25 ให้ยาปฏิชีวนะ 1 เดือนกับต่อมที่คลำได้ ปัจจุบันเลิกแล้ว (เจาะพิสูจน์ต่อมทันที) · ก้อนเล็กที่ชัดอาจตัด excisional พร้อม frozen section",
 mnemonic="<b>'แผลองคชาตไม่หาย = ตัดชิ้นเนื้อ ไม่ใช่รอยา'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ชาย 50 ปีก้อนหูดดอกกะหล่ำ 6 ซม. ที่ glans กดเบียดเนื้อข้างใต้ → biopsy ลึกเพื่อแยก Buschke-Löwenstein กับ SCC",
  "ชาย 70 ปีชิ้นเนื้อ SCC grade 3 ลุกลาม corpus spongiosum คลำต่อมไม่ได้ → invasive LN staging (DSNB) ไม่เฝ้าดูเฉย ๆ",
  "ชาย 60 ปี SCC ที่ glans วางแผน organ-sparing → MRI ประเมินการลุกลาม corpora ก่อนผ่าตัด"])

mk(Q, 173, [84,'s24'],
 stem="A 58-year-old man with long-standing phimosis has biopsy-proven squamous cell carcinoma of the glans penis. To which lymph node group does this tumor most often metastasize first?",
 opts=["Obturator lymph nodes","Para-aortic lymph nodes","Inguinal lymph nodes","Interaortocaval lymph nodes","Perirectal lymph nodes"],
 interp="ชาย 58 ปี phimosis มี SCC ที่ glans ยืนยันด้วยชิ้นเนื้อ → ถาม<b>ต่อมน้ำเหลืองด่านแรก</b>ที่มะเร็งกระจายไป ต้องใช้หลัก lymphatic drainage ของผิวองคชาตและ glans ซึ่งไหลลงขาหนีบ",
 why="Penile SCC กระจาย<b>ทางน้ำเหลืองเป็นลำดับขั้น</b>: lymphatic ของผิวองคชาต prepuce และ glans ไหลไปที่ <b>superficial inguinal nodes</b> ก่อน (sentinel node มักอยู่กลุ่ม superomedial ใกล้ saphenofemoral junction) → deep inguinal รอบ femoral vein (node of Cloquet) → <b>pelvic nodes</b> (external/internal iliac, obturator) · lymphatic ไขว้กันที่ฐานองคชาตจึงไปได้<b>ทั้งสองข้าง</b> · การข้ามไป pelvic โดยไม่ผ่าน inguinal (skip metastasis) แทบไม่พบ · กระจายทางเลือดไปปอด ตับ กระดูกเกิดช้าและน้อย · สถานะต่อมน้ำเหลืองเป็น<b>ปัจจัยพยากรณ์สำคัญที่สุด</b> · ต่างจากมะเร็งอัณฑะที่ lymphatic วิ่งตาม gonadal vessels ไป retroperitoneum · สไลด์หน้า 84 <b>\"Primary LN metastasis : inguinal LN\"</b>",
 wrong={
  "A":"Obturator เป็นต่อม pelvic ซึ่งเป็น<b>ด่านที่สอง</b>ของ penile SCC หลัง inguinal บวกแล้ว ไม่ใช่ด่านแรก · จะถูกถ้าชาย 66 ปี adenocarcinoma ต่อมลูกหมาก high-risk ที่ทำ pelvic LND — กลุ่มต่อมที่พบกระจายบ่อยและเร็วที่สุดคือ obturator",
  "B":"Para-aortic เป็นด่านแรกของมะเร็ง<b>อัณฑะข้างซ้าย</b> เพราะ lymphatic ตาม gonadal vessels ไปใต้ left renal hilum — สำหรับ penile SCC ต่อม para-aortic นับเป็น M1 · จะถูกถ้าชาย 28 ปี seminoma อัณฑะซ้ายหลัง orchiectomy",
  "D":"Interaortocaval เป็นด่านแรกของมะเร็ง<b>อัณฑะข้างขวา</b> (gonadal vein ขวาเข้า IVC) ไม่เกี่ยวกับองคชาตซึ่งระบายลงขาหนีบ · จะถูกถ้าชาย 25 ปี nonseminomatous germ cell tumor ของอัณฑะขวา",
  "E":"Perirectal (mesorectal) เป็นด่านแรกของ<b>มะเร็งไส้ตรง</b> ไม่ใช่ทางระบายของผิวองคชาต · จะถูกถ้าชาย 60 ปี adenocarcinoma ของ rectum ส่วนกลาง ซึ่งกระจายไปต่อมใน mesorectum ก่อนต่อม lateral pelvic"},
 trap="สับสนกับมะเร็งอัณฑะที่ไป retroperitoneum เพราะเป็นอวัยวะเพศชายเหมือนกัน — ตัวแยกคือที่มาของ lymphatic: อัณฑะตาม gonadal vessels ขึ้นหลังท้อง ส่วนผิวองคชาต glans และ scrotum → <b>inguinal</b>",
 summary=[
  "Penile SCC ด่านแรก = <b>superficial inguinal nodes</b> → deep inguinal → pelvic (iliac, obturator)",
  "กระจายเป็นลำดับ · skip ไป pelvic โดยไม่ผ่าน inguinal แทบไม่พบ · ระบายได้ทั้งสองข้าง",
  "สถานะต่อมน้ำเหลือง = ปัจจัยพยากรณ์สำคัญที่สุด",
  "ต่อมที่คลำได้ราวครึ่งหนึ่งเป็นแค่การอักเสบ (ชีท 50%) → ต้องยืนยันด้วย FNA/biopsy",
  "อัณฑะ → retroperitoneum (ซ้าย para-aortic · ขวา interaortocaval) · ผิว scrotum → inguinal",
  "Para-aortic node ใน penile cancer = M1 · hematogenous (ปอด ตับ กระดูก) เกิดช้า"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงสไลด์หน้า 84 ชีทหน้า 24 (superficial inguinal → sentinel node → iliac) และ EAU-ASCO 2023 · จุดต่าง: ชีทหน้า 24 ใช้ stage A–D แบบเก่า ปัจจุบันใช้ TNM 8th · ต่อมที่คลำได้เป็นมะเร็งเพียง 50% ตามชีท แต่ปัจจุบันเจาะพิสูจน์ทันที",
 mnemonic="<b>'ผิวองคชาต–glans–scrotum → ขาหนีบ · อัณฑะ → หลังท้อง'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the penis",
 variants=[
  "ชาย 70 ปี SCC องคชาต คลำได้ต่อม inguinal ขวา 1 ต่อมเคลื่อนได้ → cN1 ตาม TNM 8th ยืนยันด้วย US-guided FNA",
  "ชาย 62 ปีมะเร็งผิวหนังที่ scrotum → ต่อมด่านแรกคือ inguinal ไม่ใช่ retroperitoneum",
  "ชาย 55 ปี penile SCC pT1b คลำต่อมไม่ได้ → DSNB ฉีด technetium รอบก้อนหา sentinel node ที่ขาหนีบทั้งสองข้าง"])

mk(Q, 174, [85,86],
 stem="A 62-year-old man has biopsy-proven SCC at the distal glans invading the corpora cavernosa. Which primary surgery is most appropriate?",
 opts=["Circumcision alone","Topical imiquimod therapy","Total glansectomy","Partial penectomy","Total penectomy with perineal urethrostomy"],
 interp="ชาย 62 ปี SCC ที่ส่วนปลาย glans <b>ลุกลาม corpora cavernosa</b> (= T3 ตาม TNM 8th) → ถามการผ่าตัดก้อนต้นที่เหมาะสม ต้องใช้หลักเลือกวิธีตามตำแหน่งและความลึก",
 why="การผ่าตัดก้อนต้นเลือกตาม<b>ตำแหน่งและความลึก (TNM 8th)</b>: ก้อนจำกัดที่ prepuce → circumcision · PeIN/Ta/T1 ที่ glans → organ-sparing (topical, laser, wide local excision, glans resurfacing) · <b>T2</b> ลุกลาม corpus spongiosum จำกัดที่ glans → glansectomy ± reconstruction · <b>T3 ลุกลาม corpora cavernosa → partial penectomy</b>: รัด tourniquet ที่โคน ตัด corpora เหนือก้อน เย็บปิด tunica เหลือ urethra ยาวกว่าแล้วทำ neomeatus (ภาพ A–E) ให้ตอพอยืนปัสสาวะได้ · ขอบตัด: EAU ปัจจุบันยอมรับ <b>5–10 มม.</b> ที่ไม่มีมะเร็ง (ส่ง frozen section ถ้าไม่แน่ใจ) ไม่จำเป็นต้อง 2 ซม. · ก้อนลามถึงโคนจนตอไม่พอ → total penectomy + perineal urethrostomy · สไลด์หน้า 85 ลายมือ <b>\"ตัดให้ได้ free margin ~ 1-2 cm\"</b>",
 wrong={
  "A":"Circumcision รักษาได้เฉพาะก้อน<b>จำกัดที่ prepuce</b> — ก้อนที่ glans ลุกลาม corpora cavernosa ตัดหนังหุ้มอย่างเดียวไม่ได้ขอบปลอดมะเร็ง · จะถูกถ้าชาย 60 ปีมี SCC ขนาด 1 ซม. อยู่ที่หนังหุ้มปลายเท่านั้น ไม่ลามถึง glans",
  "B":"Imiquimod (หรือ 5-FU) ทาเฉพาะที่ใช้กับ <b>PeIN</b> ที่ยังไม่ลุกลาม ไม่ใช้กับมะเร็งที่ลงลึกถึง corpora · จะถูกถ้าชาย 55 ปีมีแผ่นแดงกำมะหยี่ที่ glans ชิ้นเนื้อเป็น PeIN ไม่มีการลุกลามผ่าน basement membrane",
  "C":"Total glansectomy เป็นมาตรฐานของ <b>T2</b> ที่ลุกลามแค่ corpus spongiosum ของ glans — เมื่อเข้าถึง corpora cavernosa ต้องตัดสูงกว่า glans · จะถูกถ้าชาย 62 ปี SCC ที่ glans ลุกลาม corpus spongiosum แต่ MRI ไม่พบการลุกลาม corpora cavernosa",
  "E":"Total penectomy + perineal urethrostomy ใช้เมื่อก้อนลามถึงโคนจนตัดแล้วตอไม่พอยืนปัสสาวะ — เกินจำเป็นกับก้อนส่วนปลาย · จะถูกถ้าชาย 70 ปี SCC ลามถึงโคน shaft ซึ่งถ้าตัดให้ขอบปลอดมะเร็งจะเหลือตอสั้นเกินกว่าจะยืนปัสสาวะได้"},
 trap="ก้อนอยู่ที่ glans จึงอยากเลือก glansectomy เพื่อเก็บอวัยวะ — ตัวแยกคือ<b>ความลึก</b>: corpus spongiosum (T2) → glansectomy · <b>corpora cavernosa (T3) → partial penectomy</b>",
 summary=[
  "T3 (corpora cavernosa) ที่ส่วนปลาย → <b>partial penectomy</b> ขอบปลอดมะเร็ง ตอยังยืนปัสสาวะได้",
  "Prepuce อย่างเดียว → circumcision · PeIN/Ta/T1 → topical 5-FU/imiquimod, laser, WLE, glans resurfacing",
  "T2 จำกัดที่ glans → partial/total glansectomy ± reconstruction",
  "ลามถึงโคน/ตอไม่พอ → total penectomy + perineal urethrostomy",
  "ขอบตัด: EAU <b>5–10 มม.</b> ยอมรับได้ (frozen section ถ้าสงสัย) · ลายมือ 1–2 cm เป็นเกณฑ์เดิม",
  "ขั้นตอน partial: tourniquet ที่โคน → ตัด corpora → ปิด tunica → urethra ยาวกว่า → neomeatus"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — EAU-ASCO 2023 ให้ partial penectomy เมื่อลุกลาม corpora cavernosa (T3) ตรงกับสไลด์หน้า 85–86 · จุดต่าง: ลายมือหน้า 85 \"free margin ~ 1-2 cm\" เป็นเกณฑ์เดิม ปัจจุบันขอบ 5–10 มม. ก็พอ · สไลด์ไม่ได้พูดถึง glansectomy ของ T2",
 mnemonic="<b>'Spongiosum = Glans off · Cavernosa = Partial · ถึงโคน = Total + perineum'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025",
 variants=[
  "ชาย 66 ปีระหว่าง partial penectomy frozen section ขอบ urethra ยังมีมะเร็ง → ตัดเพิ่มจนขอบปลอดมะเร็ง",
  "ชาย 50 ปี SCC 8 มม. ที่ glans ลุกลามแค่ใต้เยื่อบุ (T1a) ต้องการเก็บอวัยวะ → wide local excision หรือ laser",
  "ชาย 78 ปีไม่พร้อมผ่าตัด SCC ที่ glans 2.5 ซม. ลุกลาม corpus spongiosum → brachytherapy เป็นทางเลือก organ-preserving"])

mk(Q, 175, [87,'s25'],
 stem="A 70-year-old man has penile SCC extending to the base of the shaft. Which operation is most appropriate?",
 opts=["Total penectomy with perineal urethrostomy","Partial penectomy with a two-centimeter proximal margin","Circumcision with wide local excision","Total glansectomy with skin grafting","Topical fluorouracil followed by laser ablation"],
 interp="ชาย 70 ปี SCC องคชาต<b>ลามถึงโคน shaft</b> → ถามการผ่าตัดก้อนต้นที่เหมาะสม ต้องใช้หลักว่าเลือก partial หรือ total ตาม<b>ตอที่เหลือหลังได้ขอบปลอดมะเร็ง</b>",
 why="เมื่อก้อน<b>ลามถึงโคน shaft</b> การตัดให้ได้ขอบปลอดมะเร็งจะเหลือตอสั้นเกินกว่าจะยืนปัสสาวะได้ → <b>total penectomy</b>: ตัด corpora cavernosa ถึง crura ใต้ pubic arch แล้วย้ายรูเปิด urethra มาที่ฝีเย็บ (<b>perineal urethrostomy</b>) ผู้ป่วยนั่งปัสสาวะ (ภาพหน้า 87) · EAU-ASCO 2023 ให้ total penectomy + perineal urethrostomy ในก้อนใหญ่ลุกลามที่ทำ partial ไม่ได้ · หลักตัดสินจึงไม่ใช่ขนาดก้อนอย่างเดียว แต่คือ<b>ความยาวตอหลังได้ negative margin</b> · ก้อน T4 ลามเข้า scrotum/prostate หรือต่อมติดแน่นควรพิจารณา neoadjuvant chemo ก่อน · ภาวะแทรกซ้อนสำคัญคือ meatal stenosis ของรูเปิดใหม่ และผลทางจิตใจ/เพศที่ต้องให้คำปรึกษา · ชีทหน้า 25 <b>\"ตัดองคชาตออกหมด (total amputation) ถึง crura ของ corpora cavernosa แล้วเปิดรูช่องถ่ายปัสสาวะไว้ที่ฝีเย็บ (perineal urethrostomy)\"</b>",
 wrong={
  "B":"Partial penectomy เหมาะกับก้อนส่วนปลาย — ก้อนถึงโคนตัดขอบ 2 ซม. แทบไม่เหลือตอ ยืนปัสสาวะไม่ได้ · จะถูกถ้าชาย 65 ปี SCC ที่ glans ลุกลาม corpora cavernosa ส่วนปลาย ตัดขอบ 2 ซม. ตามเกณฑ์เดิมแล้วตอยังยาวพอ (ปัจจุบันขอบ 5–10 มม. ก็พอ)",
  "C":"Circumcision ร่วมกับ wide local excision ใช้กับก้อนที่ prepuce หรือรอยโรคตื้นขนาดเล็ก ไม่พอสำหรับก้อนลามถึงโคน · จะถูกถ้าชาย 58 ปี SCC 1 ซม. ด้านในหนังหุ้มปลาย ลามเล็กน้อยถึงร่อง coronal ไม่ลุกลามลึก",
  "D":"Total glansectomy + skin graft ใช้กับ <b>T2</b> ที่จำกัดอยู่ใน glans — ก้อนที่ลามถึงโคนอยู่นอก glans ไปมาก · จะถูกถ้าชาย 60 ปี SCC ลุกลาม corpus spongiosum ของ glans ไม่ถึง corpora cavernosa ต้องการเก็บความยาวองคชาต",
  "E":"Topical 5-FU แล้ว laser ใช้กับ <b>PeIN</b> หรือ Ta/T1 ตื้น ไม่ใช้กับมะเร็งลุกลามถึงโคน · จะถูกถ้าชาย 50 ปี PeIN ที่ glans ทา 5-FU แล้วยังเหลือรอยโรคบางส่วน ชิ้นเนื้อไม่ลุกลาม"},
 trap="เสียดายอวัยวะจึงเลือก partial — หลักไม่ใช่ขนาดก้อน แต่คือ<b>ตอที่เหลือหลังได้ขอบปลอดมะเร็ง</b> ถ้ายืนปัสสาวะไม่ได้ → total + perineal urethrostomy",
 summary=[
  "ลามถึงโคน/ตอไม่พอ → <b>total penectomy + perineal urethrostomy</b> (นั่งปัสสาวะ)",
  "ตัด corpora ถึง crura · ย้ายรูเปิด urethra มาที่ฝีเย็บ",
  "เลือก partial vs total ตาม<b>ความยาวตอหลังได้ negative margin</b>",
  "T3 ส่วนปลาย → partial · T2 glans → glansectomy · prepuce → circumcision · PeIN → topical/laser",
  "T4 (scrotum, prostate, pubis) หรือต่อมติดแน่น → neoadjuvant chemo ก่อนพิจารณาผ่าตัด",
  "แทรกซ้อน: meatal stenosis ของ urethrostomy · ผลทางจิตใจ/เพศ ต้องให้คำปรึกษา"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงสไลด์หน้า 87 ชีทหน้า 25 และ EAU-ASCO 2023 (total penectomy + perineal urethrostomy เมื่อทำ partial ไม่ได้) · จุดต่าง: ชีทหน้า 25 ใช้ขอบ 2 ซม. สำหรับ partial ปัจจุบัน 5–10 มม. ก็พอ บางรายที่เคยต้อง total จึงทำ partial ได้",
 mnemonic="<b>'ยืนฉี่ได้ = Partial · ยืนฉี่ไม่ได้ = Total + Perineum'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ชาย 75 ปีหลัง total penectomy + perineal urethrostomy ปัสสาวะลำบากลงเรื่อย ๆ → meatal stenosis ของรูเปิดใหม่ ขยายหรือแก้รูเปิด",
  "ชาย 60 ปี penile SCC ลามเข้า scrotum และผิว pubis (T4) → neoadjuvant cisplatin-based chemo แล้วประเมินผ่าตัด",
  "ชาย 66 ปีก้อนกลางลำ shaft ตัดได้ขอบปลอดมะเร็งแล้วตอยังพอยืนปัสสาวะ → partial penectomy ไม่ต้อง total"])

mk(Q, 176, [88,'s25'],
 stem="A 57-year-old man has a 3-cm ulcerated squamous cell carcinoma of the glans with foul-smelling discharge. A firm, mobile 2-cm right inguinal lymph node is palpable; the left groin is normal. CT shows no pelvic or distant disease. What is the most appropriate next step for the right inguinal node?",
 opts=["Ultrasound-guided fine-needle aspiration","Oral antibiotics for four to six weeks, then reassessment","Clinical observation every three months","Radiotherapy to the right groin alone","Dynamic sentinel node biopsy of the right groin"],
 interp="ชาย 57 ปี penile SCC แผลติดเชื้อมีกลิ่นเหม็น คลำได้<b>ต่อม inguinal ขวา 1 ต่อมเคลื่อนได้</b> (cN1) ไม่มีโรค pelvic/ไกล → ถามขั้นต่อไปของต่อมนี้ ต้องใช้หลักว่าต่อมที่คลำได้ต้อง<b>พิสูจน์ด้วยพยาธิ</b>",
 why="ต่อม inguinal ที่คลำได้ใน penile SCC (cN1–2) แม้ราวครึ่งหนึ่งเป็นต่อมอักเสบจากแผลติดเชื้อ แต่ต้อง<b>ยืนยันด้วยพยาธิวิทยาทันที</b> โดย <b>US-guided FNA</b> (หรือ core/excisional biopsy ถ้า FNA ลบแต่ยังสงสัย) · EAU-ASCO 2023: ต่อมที่คลำได้หรือสงสัย → image-guided biopsy ถ้าบวก → <b>radical ILND</b> ข้างนั้น และ stage ข้างที่คลำไม่ได้ด้วย · การให้ยาปฏิชีวนะหลายสัปดาห์แล้วรอดูเป็นแนวทางยุคก่อน FNA ทำให้ผ่าตัดช้า และต่อมที่ยุบลงยังมีมะเร็งได้ — ยาปฏิชีวนะให้ลดการติดเชื้อของแผลได้ แต่<b>ไม่ใช้ตัดสินว่าต่อมเป็นมะเร็ง</b> · DSNB ใช้เฉพาะ cN0 เพราะต่อมที่มีมะเร็งเต็มไม่จับสาร (false negative) · ชีทหน้า 25 <b>\"ส่วนมะเร็งที่คลำต่อมน้ำเหลืองได้ ให้ยาปฏิชีวนะประมาณ 1 เดือน ถ้ายุบให้เฝ้าดูต่อไป\"</b>",
 wrong={
  "B":"ให้ยาปฏิชีวนะแล้วรอดูเป็นแนวทางเก่าในชีท ทำให้รักษาช้า และต่อมที่ยุบยังมีมะเร็งได้ · ไม่มีสถานการณ์ใดในปัจจุบันที่การให้ยาปฏิชีวนะแล้วรอดูเป็นวิธีประเมินต่อม inguinal ที่คลำได้ใน penile SCC เพราะต้องยืนยันด้วยพยาธิวิทยา",
  "C":"เฝ้าดูใช้กับ <b>cN0 ความเสี่ยงต่ำ</b> (PeIN, Ta, pT1a grade ต่ำ) ที่มาติดตามได้สม่ำเสมอ — ต่อมที่คลำได้ปล่อยไว้ไม่ได้ · จะถูกถ้าชาย 60 ปี SCC pT1a grade 1 ที่ glans คลำต่อมไม่ได้ทั้งสองข้าง และมาตรวจติดตามได้",
  "D":"RT ที่ขาหนีบไม่ใช่การรักษาต่อมที่ยังไม่รู้ผลและผ่าตัดได้ ใช้เป็น adjuvant (pN2–3) หรือประคับประคอง · จะถูกถ้าชาย 80 ปีต่อม inguinal ขวามีมะเร็งยืนยันแล้ว ติดแน่นผ่าตัดไม่ได้ และร่างกายไม่พร้อมรับเคมี ต้องการควบคุมเฉพาะที่",
  "E":"DSNB ใช้เฉพาะ <b>cN0</b> — ต่อมที่มีมะเร็งแทนที่จนสารรังสีไม่เข้าทำให้ผลลบลวง · จะถูกถ้าชาย 60 ปี SCC pT1b ที่ glans คลำต่อมขวาไม่ได้ และต้องการ stage ต่อมขาหนีบขวา"},
 trap="แผลติดเชื้อมีหนองกลิ่นเหม็น + ชีทบอกต่อมคลำได้เป็นการอักเสบ 50% และให้ยา 1 เดือน ทำให้เลือกยาปฏิชีวนะ — ปัจจุบัน <b>คลำได้ = เจาะพิสูจน์</b> ไม่รอยา",
 summary=[
  "Penile SCC คลำต่อม inguinal ได้ (cN1–2) → <b>US-guided FNA/biopsy ทันที</b>",
  "FNA บวก → <b>radical ILND</b> ข้างนั้น · FNA ลบแต่ยังสงสัย → ทำซ้ำหรือ excisional biopsy",
  "ต่อมที่คลำได้ราวครึ่งหนึ่งเป็นการอักเสบ แต่ไม่ใช้ยาปฏิชีวนะแยก",
  "cN0 เสี่ยงสูง (≥pT1b) → DSNB หรือ modified ILND · เสี่ยงต่ำ → เฝ้าดู",
  "TNM 8th: cN1 = 1 ต่อมข้างเดียวเคลื่อนได้ · cN2 = หลายต่อมหรือสองข้าง · cN3 = ติดแน่นหรือ pelvic",
  "ข้างที่คลำไม่ได้ในผู้ป่วย cN+ ต้อง stage ด้วย เพราะ lymphatic ไขว้ข้างได้"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — EAU-ASCO 2023 ให้ image-guided biopsy ต่อมที่คลำได้ · จุดต่าง: ชีทหน้า 25 ให้ยาปฏิชีวนะ 1 เดือนก่อนตัดสินผ่าตัด เป็นแนวทางยุคก่อน FNA ปัจจุบันไม่ใช้เพราะทำให้รักษาช้า · ลายมือสไลด์หน้า 88 ยังถูกว่า LN +ve → เลาะต่อ",
 mnemonic="<b>'Palpable node = Prove it (FNA) ไม่ใช่ Pill (antibiotic)'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025",
 variants=[
  "ชาย 63 ปี penile SCC FNA ต่อม inguinal ขวาลบ แต่ต่อมยังแข็งโต → FNA ซ้ำหรือ excisional biopsy",
  "ชาย 59 ปี FNA ต่อม inguinal ขวาบวก ข้างซ้ายคลำไม่ได้ → radical ILND ขวา และ stage ข้างซ้ายด้วย DSNB หรือ modified ILND",
  "ชาย 66 ปีหลัง radical ILND ขาบวม มีน้ำเหลืองคั่งใต้แผล → ภาวะแทรกซ้อนพบบ่อยของ ILND (lymphocele, lymphedema)"])

mk(Q, 177, [88],
 stem="A 61-year-old man underwent partial penectomy for squamous cell carcinoma of the glans. Because of a palpable right inguinal node with positive fine-needle aspiration, he also had right radical inguinal lymphadenectomy. Pathology shows metastasis in four right inguinal nodes without extranodal extension. CT shows no enlarged pelvic nodes or distant metastasis. Which is the most appropriate next step?",
 opts=["Observation with groin examination every three months","Retroperitoneal lymph node dissection","Completion total penectomy","Pelvic dissection only if pelvic nodes enlarge on CT","Ipsilateral pelvic lymph node dissection"],
 interp="ชาย 61 ปี หลัง partial penectomy + radical ILND ขวา พบ<b>ต่อม inguinal บวก 4 ต่อมข้างเดียว</b> ไม่มี ENE (pN2) CT pelvis ปกติ → ถามขั้นต่อไป ต้องใช้หลักว่าจำนวนต่อมบวกบอกความเสี่ยง pelvic node แฝง",
 why="Penile SCC กระจายเป็นลำดับ inguinal → pelvic · โอกาสมี<b>มะเร็งแฝงใน pelvic node</b> สัมพันธ์กับ<b>จำนวนต่อม inguinal ที่บวก</b>และ <b>extranodal extension</b>: บวก 1–2 ต่อมไม่มี ENE (pN1) โอกาสต่ำ ส่วน<b>บวก ≥3 ต่อมข้างเดียว (pN2) หรือมี ENE (pN3)</b> โอกาสสูง และ CT ไม่ไวพอจับ micrometastasis → EAU-ASCO 2023 แนะนำ <b>prophylactic ipsilateral pelvic LND</b> (open หรือ minimally invasive) ข้างที่บวก ทำพร้อมหรือตามหลัง ILND ในเวลาไม่นาน · เลาะต่อม external iliac, internal iliac และ obturator · หลังผ่าตัดกลุ่ม pN2–3 พิจารณา adjuvant RT ± chemo หรือ chemo · ต่อม para-aortic นับเป็น M1 จึงไม่เลาะ retroperitoneum · สไลด์หน้า 88 ลายมือ <b>\"ถ้า LN +ve → ตามไปเลาะ LN ในท้อง\"</b>",
 wrong={
  "A":"เฝ้าดูขาหนีบใช้เมื่อผลต่อมลบ (pN0) — pN2 ปล่อยไว้เสี่ยงกลับเป็นซ้ำในเชิงกรานซึ่งรักษายากและพยากรณ์แย่ · จะถูกถ้าชาย 60 ปี SCC pT1b ทำ DSNB ขาหนีบทั้งสองข้างแล้วผลลบทั้งหมด",
  "B":"RPLND เป็นการเลาะต่อมของ<b>มะเร็งอัณฑะ</b> · ใน penile SCC ต่อม para-aortic เป็น M1 ไม่ใช่ regional ที่เลาะเพื่อหายขาด · จะถูกถ้าชาย 26 ปี nonseminoma หลัง BEP ครบ markers ปกติ แต่เหลือก้อน retroperitoneum 3 ซม.",
  "C":"ต่อมบวกไม่ได้แปลว่าก้อนต้นควบคุมไม่ได้ — partial penectomy ที่ขอบปลอดมะเร็งแล้วไม่ต้องตัดเพิ่ม · จะถูกถ้าชาย 65 ปีมะเร็งกลับเป็นซ้ำที่ตอหลัง partial penectomy ลามถึงโคน ตัดซ้ำแล้วตอจะไม่พอยืนปัสสาวะ",
  "D":"รอให้ต่อม pelvic โตบน CT เป็นแนวทางของ <b>pN1</b> (1–2 ต่อม ไม่มี ENE) ที่ความเสี่ยงต่ำ · ใน pN2 CT ไม่ไวพอจับมะเร็งขนาดเล็ก · จะถูกถ้าชาย 60 ปีหลัง radical ILND พบต่อมบวก 1 ต่อมไม่มี ENE และ CT pelvis ปกติ"},
 trap="CT pelvis ปกติทำให้คิดว่าไม่ต้องเลาะต่อ — CT ไม่เห็นมะเร็งขนาดเล็ก การตัดสินใจใช้<b>ผลพยาธิของต่อม inguinal</b>: ≥3 ต่อมข้างเดียว หรือมี ENE → pelvic LND",
 summary=[
  "Inguinal บวก <b>≥3 ต่อมข้างเดียว (pN2) หรือ ENE (pN3)</b> → <b>ipsilateral pelvic LND</b>",
  "ลำดับการกระจาย: superficial → deep inguinal → pelvic (external/internal iliac, obturator)",
  "pN1 (1–2 ต่อม ไม่มี ENE) → ไม่ต้อง pelvic LND ติดตามได้",
  "CT/MRI ไม่ไวพอจับ micrometastasis → ใช้ผลพยาธิตัดสิน",
  "หลัง pN2–3 → พิจารณา adjuvant RT ± chemo (EAU-ASCO 2023)",
  "Para-aortic node ใน penile cancer = M1 ไม่ใช่ regional"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงลายมือสไลด์หน้า 88 และ EAU-ASCO 2023 (pelvic LND เมื่อ ≥3 ต่อมข้างเดียวหรือ ENE · weak recommendation) · จุดต่าง: ลายมือ \"ถ้า LN +ve → ตามไปเลาะ LN ในท้อง\" กว้างกว่า guideline — ปัจจุบัน pN1 ไม่ต้องทำ",
 mnemonic="<b>'3 ต่อม หรือทะลุแคปซูล → ลงเชิงกราน'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023 (updated 2026); NCCN Guidelines: Penile Cancer 2025",
 variants=[
  "ชาย 64 ปี ILND ขวาพบต่อมบวก 1 ต่อมแต่มี extranodal extension → pelvic LND ขวา + พิจารณา adjuvant",
  "ชาย 62 ปี ILND พบต่อมบวก 3 ต่อมที่ขวา ข้างซ้ายเป็น pN0 → pelvic LND เฉพาะข้างขวา",
  "ชาย 70 ปีหลัง ILND + pelvic LND พบต่อม pelvic บวก (pN3) → adjuvant RT ± chemo"])

mk(Q, 178, [88,'s25'],
 stem="A 55-year-old man has squamous cell carcinoma of the glans penis. Examination reveals a 5-cm hard right inguinal mass fixed to the overlying skin and deep tissues; fine-needle aspiration confirms metastatic squamous cell carcinoma. CT shows no distant metastasis. He is fit and has normal renal function. What is the most appropriate management of the inguinal disease?",
 opts=["Immediate bilateral radical inguinal lymphadenectomy","Best supportive care without further treatment","Radiotherapy to the inguinal region alone","Neoadjuvant chemotherapy, then lymphadenectomy","Dynamic sentinel node biopsy of both groins"],
 interp="ชาย 55 ปี penile SCC มี<b>ก้อนต่อม inguinal 5 ซม. ติดแน่นกับผิวและเนื้อลึก</b> FNA บวก (cN3) ไม่มีกระจายไกล แข็งแรงไตปกติ → ถามการรักษาต่อม ต้องใช้หลักว่าต่อมติดแน่นให้เคมีนำก่อนผ่าตัด",
 why="ต่อม inguinal <b>ติดแน่นหรือก้อนใหญ่ (cN3 ตาม TNM 8th)</b> หรือ pelvic node บวก ถ้าผ่าตัดทันทีมักได้ขอบไม่ปลอดมะเร็ง แผลแยก และกลับเป็นซ้ำสูง → EAU-ASCO 2023 แนะนำ <b>neoadjuvant cisplatin + taxane-based chemotherapy</b> ในผู้ที่รับเคมีได้ สูตรที่มีหลักฐานคือ <b>TIP (paclitaxel, ifosfamide, cisplatin) 4 รอบ</b> (phase II ตอบสนองราวครึ่งหนึ่ง) แล้วทำ <b>consolidative radical ILND ± pelvic LND</b> ในผู้ที่ตอบสนองหรือโรคคงที่ ราว 5–8 สัปดาห์หลังเคมี · ผู้ที่รับ cisplatin ไม่ได้ → chemoradiation/RT หรือประคับประคอง · ต่อมเคลื่อนได้ (cN1–2) จึงจะเลาะทันที · สไลด์หน้า 88 ลายมือ <b>\"ถ้าเจอ tumor อยู่ → ให้ CMT\"</b>",
 wrong={
  "A":"ILND ทันทีเป็นมาตรฐานของ <b>cN1–2 ที่เคลื่อนได้</b> — ต่อมติดแน่นผ่าตัดทันทีมักได้ขอบไม่ปลอดมะเร็งและแผลแยกสูง · จะถูกถ้าชาย 60 ปี penile SCC คลำต่อม inguinal ได้ทั้งสองข้าง เคลื่อนได้ FNA บวกทั้งสองข้าง (cN2)",
  "B":"ชีทถือว่าต่อมติดแน่น (stage D) ไม่เหมาะผ่าตัด แต่ผู้ป่วยแข็งแรงไม่มีกระจายไกล ยังหวังหายขาดด้วยเคมีนำแล้วผ่าตัด · จะถูกถ้าชาย 80 ปีนอนติดเตียง penile SCC กระจายปอดและตับ และไม่ต้องการรักษาเพิ่ม",
  "C":"RT อย่างเดียวไม่ใช่มาตรฐานเพื่อหายขาด ใช้เป็น adjuvant หรือในผู้ไม่พร้อมผ่าตัด/รับ cisplatin · จะถูกถ้าชาย 82 ปีไตเสื่อมรับ cisplatin ไม่ได้ ร่างกายไม่พร้อมผ่าตัด มีต่อม inguinal ติดแน่นเจ็บ ต้องการควบคุมเฉพาะที่",
  "E":"DSNB ใช้เฉพาะ <b>cN0</b> · ต่อมที่มีมะเร็งเต็มจับสารไม่ได้ และผู้ป่วยในโจทย์ยืนยันมะเร็งแล้ว · จะถูกถ้าชาย 58 ปี SCC pT2 ที่ glans คลำต่อมไม่ได้ทั้งสองข้าง ต้องการ stage ขาหนีบ"},
 trap="ชีทจัดต่อมติดแน่นเป็น stage D 'ไม่เหมาะผ่าตัด' จึงเลือกประคับประคอง หรือคิดว่าต่อมบวกต้องเลาะทันที — ตัวแยก: <b>เคลื่อนได้ → ILND · ติดแน่น/ใหญ่ (cN3) → เคมีนำแล้วผ่าตัด</b>",
 summary=[
  "ต่อม inguinal <b>ติดแน่น/ใหญ่ หรือ pelvic node (cN3)</b> → <b>neoadjuvant TIP 4 รอบ → consolidative ILND ± PLND</b>",
  "TIP = paclitaxel + ifosfamide + cisplatin · ตอบสนองราวครึ่งหนึ่ง · ผ่าตัด 5–8 สัปดาห์หลังเคมี",
  "cN1–2 เคลื่อนได้ → radical ILND ทันที · cN0 เสี่ยงสูง → DSNB หรือ modified ILND",
  "รับ cisplatin ไม่ได้ → chemoradiation/RT หรือประคับประคอง",
  "โรคลุกลามระหว่างเคมี → ไม่ผ่าตัด เปลี่ยนเป็น systemic/palliative",
  "ลายมือสไลด์หน้า 88 \"ถ้าเจอ tumor อยู่ → ให้ CMT\" สอดคล้องแต่ไม่ได้บอกลำดับ"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — EAU-ASCO 2023 และ NCCN 2025 ให้เคมีนำ (TIP) ใน cN3 แล้วผ่าตัดถ้าตอบสนอง · จุดต่าง: ชีทหน้า 25 จัดต่อมติดแน่นเป็น stage D \"ไม่เหมาะสำหรับการผ่าตัด\" ปัจจุบันยังหวังหายขาด · ลายมือหน้า 88 \"ให้ CMT\" ไม่ได้บอกว่าก่อนหรือหลังผ่าตัด",
 mnemonic="<b>'Fixed node = Fire chemo first (TIP) แล้วค่อยเลาะ'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025; Pagliaro LC et al. J Clin Oncol 2010;28:3851 (neoadjuvant TIP phase II)",
 variants=[
  "ชาย 57 ปี cN3 หลัง TIP 4 รอบต่อมยุบลงชัดเจน → consolidative radical ILND + ipsilateral pelvic LND",
  "ชาย 60 ปี cN3 ระหว่าง TIP ต่อมโตขึ้น → ไม่ผ่าตัด เปลี่ยนเป็น systemic ลำดับถัดไปหรือประคับประคอง",
  "ชาย 66 ปี CT ก่อนรักษาพบต่อม pelvic โตและ biopsy บวก → cN3 ให้ neoadjuvant chemo ก่อนผ่าตัดเช่นกัน"])

mk(Q, 179, ['s25'],
 stem="A 52-year-old uncircumcised man has a 1.5-cm, sharply demarcated, shiny, velvety red plaque on the glans penis for eight months. It is painless and has not improved with topical antifungal and corticosteroid creams. Biopsy shows full-thickness keratinocyte atypia with an intact basement membrane. What is the diagnosis?",
 opts=["Bowen's disease","Leukoplakia","Erythroplasia of Queyrat","Buschke-Löwenstein tumor","Balanitis xerotica obliterans"],
 interp="ชายไม่ขลิบ <b>แผ่นแดงกำมะหยี่ขอบชัดที่ glans</b> 8 เดือน ไม่เจ็บ ยาทาไม่ได้ผล ชิ้นเนื้อ<b>เซลล์ผิดปกติเต็มชั้นแต่ basement membrane สมบูรณ์</b> = carcinoma in situ → ถามชื่อรอยโรค ใช้หลักเรียกชื่อ CIS ตามตำแหน่ง",
 why="ชิ้นเนื้อ<b>เซลล์ผิดปกติเต็มความหนาของเยื่อบุแต่ไม่ผ่าน basement membrane</b> = <b>squamous cell carcinoma in situ</b> ซึ่งปัจจุบันรวมเรียก <b>penile intraepithelial neoplasia (PeIN)</b> ส่วนใหญ่สัมพันธ์กับ HPV · ชื่อคลินิกแยกตาม<b>ตำแหน่ง</b>: บน<b>เยื่อบุ glans หรือด้านในหนังหุ้ม</b> เป็นแผ่นแดง มันวาว กำมะหยี่ ขอบชัด = <b>erythroplasia of Queyrat</b> · บน<b>ผิวหนัง shaft</b> ที่มีเคราติน เป็นแผ่นแดงมีขุย = <b>Bowen's disease</b> · ไม่รักษาจะกลายเป็น invasive SCC ได้ราว 10–30% · EAU-ASCO 2023: topical 5-FU หรือ imiquimod เป็นลำดับแรก ไม่ตอบสนอง → laser CO2/Nd:YAG, wide local excision หรือ glans resurfacing และติดตามระยะยาวเพราะกลับเป็นซ้ำได้ · ชีทหน้า 25 <b>\"erythroplasia of Queyrat และ Bowen's disease ซึ่งเป็น carcinoma in situ\"</b>",
 wrong={
  "A":"Bowen's disease เป็น CIS ชนิดเดียวกันทางพยาธิ แต่เกิดบน<b>ผิวหนัง shaft ที่มีเคราติน</b> เป็นแผ่นแดงมีขุยหรือสะเก็ด ไม่ใช่เยื่อบุ glans · จะถูกถ้าชาย 60 ปีมีแผ่นแดงมีขุยขอบชัดที่ผิวหนัง shaft ชิ้นเนื้อ atypia เต็มชั้นไม่ลุกลาม",
  "B":"Leukoplakia เป็นแผ่น<b>ขาว</b>หนาบนเยื่อบุ (precancerous) ชิ้นเนื้อเป็น hyperkeratosis อาจมี dysplasia บางส่วน ไม่ใช่แผ่นแดงที่ atypia เต็มชั้น · จะถูกถ้าชาย 55 ปีมีแผ่นขาวหนาขูดไม่ออกที่ glans ชิ้นเนื้อ hyperkeratosis ไม่มี CIS",
  "D":"Buschke-Löwenstein tumor เป็น giant condyloma ก้อนหูดใหญ่ดันเนื้อข้างใต้ เซลล์ไม่ผิดปกติชัด ไม่ใช่แผ่นแบนสีแดง · จะถูกถ้าชาย 45 ปีมีก้อนหูดดอกกะหล่ำ 8 ซม. ที่ glans โตเร็ว กดเบียดเนื้อข้างใต้ ชิ้นเนื้อไม่มี cytologic atypia ชัด",
  "E":"BXO (lichen sclerosus) เป็นแผ่น<b>ขาวซีดแข็ง</b>รอบ meatus ทำให้ meatal stenosis/phimosis ไม่ใช่ CIS · จะถูกถ้าชาย 40 ปีมีแผ่นขาวแข็งรอบรูเปิดท่อปัสสาวะ ปัสสาวะพุ่งเล็กลง ชิ้นเนื้อพบ dermal sclerosis"},
 trap="Bowen's disease ก็เป็น CIS จึงสับสน — ตัวแยกคือ<b>ตำแหน่ง</b>: เยื่อบุ glans/prepuce แดงกำมะหยี่ = Queyrat · ผิวหนัง shaft มีขุย = Bowen · รอยโรคสีขาว = leukoplakia หรือ BXO",
 summary=[
  "แผ่นแดงกำมะหยี่ที่ glans/prepuce + CIS = <b>erythroplasia of Queyrat</b>",
  "CIS ที่ผิวหนัง shaft (แผ่นแดงมีขุย) = <b>Bowen's disease</b> · รวมเรียก PeIN",
  "กลายเป็น invasive SCC ได้ราว 10–30% → ต้องรักษาและติดตาม",
  "รักษา: topical 5-FU/imiquimod → laser CO2/Nd:YAG, WLE, glans resurfacing",
  "DDx: leukoplakia (ขาว precancerous) · Buschke-Löwenstein (giant condyloma) · BXO (ขาวรอบ meatus ตีบ) · Zoon balanitis (แดงแต่ไม่มี atypia)",
  "รอยแดงที่ glans ไม่หายหลังรักษา balanitis 4–6 สัปดาห์ → biopsy"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงชีทหน้า 25 และ WHO 2022 (PeIN) · จุดต่าง: ชีทจัด Queyrat/Bowen เป็นเพียง DDx ของมะเร็ง ไม่ได้บอกการรักษา ปัจจุบัน EAU-ASCO 2023 ให้ topical 5-FU/imiquimod หรือ laser · สองชื่อนี้แยกตามตำแหน่ง พยาธิเหมือนกัน",
 mnemonic="<b>'Queyrat = Red velvet on glans · Bowen = Body (shaft) scaly'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022)",
 variants=[
  "ชาย 30 ปีตุ่มสีน้ำตาลแดงหลายตุ่มที่ shaft ชิ้นเนื้อคล้าย CIS → bowenoid papulosis (HPV) มักหายเองหรือรักษาเฉพาะที่",
  "ชาย 58 ปี erythroplasia of Queyrat ทา imiquimod ครบแล้วไม่หาย → laser CO2 หรือ glans resurfacing",
  "ชาย 50 ปีแผ่นแดงชุ่มที่ glans ชิ้นเนื้อมี plasma cell หนาแน่นไม่มี atypia → Zoon balanitis รักษาด้วย circumcision"])

mk(Q, 180, ['s14'],
 stem="A 65-year-old man has weak stream, straining, and nocturia. Which of the following is a storage symptom?",
 opts=["Nocturia","Straining","Hesitancy","Intermittency","Post-micturition dribble"],
 interp="ชาย 65 ปี ปัสสาวะไม่พุ่ง ต้องเบ่ง ตื่นปัสสาวะกลางคืน = <b>LUTS</b> ที่เข้าได้กับ BPH → ถามว่าอาการใดเป็นกลุ่ม <b>storage</b> ต้องใช้การแบ่ง LUTS เป็น voiding · storage · post-micturition",
 why="LUTS แบ่งตาม ICS เป็น 3 กลุ่ม: <b>storage</b> (ช่วงเก็บปัสสาวะ) = frequency, urgency, <b>nocturia</b>, urgency incontinence · <b>voiding</b> (ช่วงขับ) = weak stream, hesitancy, intermittency, straining, splitting, terminal dribble · <b>post-micturition</b> = รู้สึกถ่ายไม่สุด, post-micturition dribble · ใน <b>BPH</b> (hyperplasia ของ gland + stroma ใน transition zone รอบ urethra) ต่อมที่โตอุดทางออก → voiding symptoms และ detrusor ที่ต้องบีบแรงจน overactive → storage symptoms · ใช้ <b>IPSS</b> (7 ข้อ 0–35: 0–7 mild · 8–19 moderate · 20–35 severe) + QoL ประเมินความรุนแรง · nocturia ต้องแยก <b>nocturnal polyuria</b> (ปัสสาวะกลางคืน &gt;33% ของทั้งวันในผู้สูงอายุ) ด้วย frequency-volume chart · ชีทหน้า 14 <b>\"อาการของการรบกวน ได้แก่ ปัสสาวะบ่อยทั้งกลางวันและกลางคืน, ต้องรีบปัสสาวะ\"</b>",
 wrong={
  "B":"Straining (ต้องเบ่งปัสสาวะ) เป็น <b>voiding symptom</b> จากทางออกอุดหรือ detrusor บีบไม่พอ เกิดขณะขับปัสสาวะ · ไม่มีสถานการณ์ใดที่ straining จัดเป็น storage symptom เพราะ storage หมายถึงอาการช่วงที่กระเพาะปัสสาวะกำลังเก็บน้ำ",
  "C":"Hesitancy (ตั้งต้นลำบาก รอนานกว่าจะเริ่มไหล) เป็น <b>voiding symptom</b> พบบ่อยใน BPH และ urethral stricture · ไม่มีสถานการณ์ใดที่ hesitancy จัดเป็น storage symptom เพราะเกิดตอนเริ่มขับปัสสาวะ ไม่ใช่ช่วงเก็บ",
  "D":"Intermittency (ปัสสาวะขาดเป็นช่วง ๆ ระหว่างถ่าย) เป็น <b>voiding symptom</b> จากการอุดกั้นหรือต้องใช้แรงเบ่งช่วย · ไม่มีสถานการณ์ใดที่ intermittency จัดเป็น storage symptom เพราะเกิดระหว่างการขับปัสสาวะ",
  "E":"Post-micturition dribble (หยดหลังถ่ายเสร็จ มักหลังเดินออกจากห้องน้ำ) เป็น <b>post-micturition symptom</b> ต่างจาก terminal dribble ที่เป็น voiding · ไม่มีสถานการณ์ใดที่จัดเป็น storage symptom เพราะเกิดหลังขับปัสสาวะเสร็จ"},
 trap="เคส BPH ทำให้คิดว่าทุกอาการคือ 'อุดกั้น' และ nocturia มักถูกจัดผิดเป็น voiding — ตัวแยก: อาการ<b>ช่วงเก็บ</b> (บ่อย รีบ ตื่นกลางคืน กลั้นไม่อยู่) = storage · อาการ<b>ขณะขับ</b> = voiding",
 summary=[
  "<b>Storage</b> = frequency · urgency · <b>nocturia</b> · urgency incontinence",
  "<b>Voiding</b> = weak stream · hesitancy · intermittency · straining · splitting · terminal dribble",
  "<b>Post-micturition</b> = รู้สึกถ่ายไม่สุด · post-micturition dribble",
  "BPH = hyperplasia ของ gland + stroma ใน transition zone รอบ urethra · ชีท: พบตั้งแต่อายุ 55 ปี",
  "IPSS 0–35: 0–7 mild · 8–19 moderate · 20–35 severe",
  "แทรกซ้อน: acute urinary retention · chronic retention + overflow incontinence",
  "Nocturia → frequency-volume chart แยก nocturnal polyuria (&gt;33% ในผู้สูงอายุ)"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตาม ICS และ EAU Male LUTS 2025 · จุดต่าง: ชีทหน้า 14 ใช้คำเก่า \"อาการของการอุดกั้น\" และ \"อาการของการรบกวน\" และจัด \"รู้สึกว่าถ่ายแล้วไม่สุด\" ไว้กับการอุดกั้น ปัจจุบันเป็น post-micturition",
 mnemonic="<b>'FUN = Frequency-Urgency-Nocturia = Storage'</b>",
 guide="EAU Guidelines on Management of Non-neurogenic Male LUTS 2025; AUA Guideline: Management of LUTS Attributed to BPH 2021 (amended 2023); Abrams P et al. ICS Standardisation of Terminology, Neurourol Urodyn 2002",
 variants=[
  "ชาย 68 ปีตื่นปัสสาวะ 4 ครั้ง ปัสสาวะกลางคืน 45% ของทั้งวัน → nocturnal polyuria ไม่ใช่ BPH อย่างเดียว",
  "ชาย 72 ปี BPH ปัสสาวะไม่ออกเลยหลังกินยาแก้หวัด ปวดท้องน้อย → acute urinary retention ใส่สายสวน + alpha-blocker แล้ว trial without catheter",
  "ชาย 75 ปีปัสสาวะเล็ดตลอด คลำกระเพาะปัสสาวะโป่ง creatinine สูง → chronic retention + overflow incontinence"])

save(Q, OUT)

# ---- แก้หลังตรวจอิสระ (ผู้ตรวจ 171–180) ----
def _R(k,f,old,new):
    v=Q[k][f]
    if isinstance(v,list):
        assert any(old in x for x in v),(k,f,old); Q[k][f]=[x.replace(old,new) for x in v]
    elif isinstance(v,dict):
        assert any(old in x for x in v.values()),(k,f,old); Q[k][f]={a:x.replace(old,new) for a,x in v.items()}
    else:
        assert old in v,(k,f,old); Q[k][f]=v.replace(old,new)
# 171: variant 2–3 ซ้ำ summary ข้อเดียวกัน (biopsy แผลไม่หาย · ตรวจ syphilis/HIV) → สถานการณ์ใหม่
_R('171','variants',"ชาย 40 ปีได้ valacyclovir รักษา herpes แล้ว 6 สัปดาห์ แผลยังไม่หาย ขอบนูนแข็ง → biopsy ตัด SCC",
   "ชาย 35 ปี genital herpes กลับเป็นซ้ำ 8 ครั้งต่อปี → suppressive therapy ด้วย valacyclovir ทุกวัน")
_R('171','variants',"ชาย 30 ปีแผลเจ็บที่องคชาต HSV PCR บวก → ยังต้องตรวจ syphilis serology และ HIV ร่วมเสมอ",
   "ชาย 42 ปีแผลแดงคล้ำที่ glans เกิดซ้ำตำแหน่งเดิมทุกครั้งหลังกินยา cotrimoxazole → fixed drug eruption หยุดยาที่สงสัย")
# 178: ช่วงเวลา 5–8 สัปดาห์ยืนยันไม่ได้ (Pagliaro 2010 ไม่ระบุ) → เขียนเป็นหลักการตาม EAU-ASCO
_R('178','why',"ในผู้ที่ตอบสนองหรือโรคคงที่ ราว 5–8 สัปดาห์หลังเคมี","ในผู้ที่ตอบสนองหรือโรคคงที่และตัดได้")
_R('178','summary',"ตอบสนองราวครึ่งหนึ่ง · ผ่าตัด 5–8 สัปดาห์หลังเคมี","phase II ตอบสนอง 50% · ผ่าตัดเมื่อตอบสนองหรือคงที่และตัดได้")
# 179: PCDS/วรรณกรรม 10–33%
_R('179','why',"ได้ราว 10–30%","ได้ราว 10–33%")
_R('179','summary',"ได้ราว 10–30%","ได้ราว 10–33%")
save(Q, OUT)
