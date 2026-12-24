import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r17.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 161, [79, 's28'],
 stem="A 30-year-old man undergoes right radical inguinal orchiectomy. Pathology shows pure seminoma confined to the testis. Postoperative tumor markers are normal, and CT of the chest, abdomen, and pelvis shows no lymphadenopathy or metastasis. Which set of options is appropriate for his subsequent management?",
 opts=["Primary retroperitoneal lymph node dissection","Three cycles of BEP chemotherapy","Hormonal therapy with diethylstilbestrol","Surveillance, radiotherapy, or carboplatin","Biopsy of the contralateral testis"],
 interp="ชาย 30 ปีหลัง orchiectomy ได้ <b>pure seminoma จำกัดในอัณฑะ</b> markers ปกติ CT ลบ = <b>clinical stage I seminoma</b> → ถามชุดทางเลือกหลังผ่าตัด หลักคือ seminoma <b>ไวต่อรังสีและเคมีบำบัดมาก</b>",
 why="Stage I seminoma หลัง orchiectomy มีโอกาสกลับเป็นซ้ำราว <b>15–20%</b> (ส่วนใหญ่ที่ retroperitoneum) และ <b>อัตรารอดเกือบ 100%</b> ไม่ว่าเลือกทางใด จึงเลือกจากผลข้างเคียงระยะยาว: (1) <b>Surveillance</b> = ทางเลือกแรก (EAU 2025) ตรวจ markers + CT เป็นระยะ ไว้รักษาเฉพาะรายที่กลับเป็นซ้ำ (2) <b>Carboplatin AUC 7 หนึ่งครั้ง</b> ถ้าต้องการ adjuvant ลด relapse เหลือราว 4–5% (3) <b>Radiotherapy</b> para-aortic <b>20 Gy</b> ได้ผลดีเพราะ seminoma <b>radiosensitive</b> แต่เสี่ยงมะเร็งทุติยภูมิและโรคหัวใจระยะยาว ปัจจุบันจึงสงวนไว้เฉพาะราย · ทั้งสามทางใช้ได้ ไม่มีเหตุให้ผ่า RPLND หรือให้ BEP หลายรอบใน stage I · สไลด์หน้า 79 <b>\"SEMINOMA – Surveillance – Radiation – Chemotherapy\"</b>",
 wrong={
  "A":"RPLND ใช้กับ non-seminoma เป็นหลักเพราะไม่ตอบสนองต่อรังสี — seminoma stage I ตอบสนองต่อรังสี/ยาดีมาก ไม่ต้องผ่าใหญ่ · จะถูกถ้าชาย 26 ปี NSGCT หลัง orchiectomy markers ปกติ CT พบ para-aortic node 1.5 cm ไม่ต้องการเคมีบำบัด",
  "B":"BEP 3 รอบเป็นมาตรฐานของโรคแพร่กระจายกลุ่มพยากรณ์ดี ใช้ใน stage I เกินจำเป็นและเสี่ยงพิษปอด ไต หู · จะถูกถ้าชาย 33 ปี pure seminoma หลัง orchiectomy CT พบต่อมน้ำเหลือง retroperitoneum 6 cm markers ปกติ ไม่มีโรคที่อื่น",
  "C":"Diethylstilbestrol เป็น estrogen ที่เคยใช้ใน CA prostate สมัยก่อน — germ cell tumor ไม่อาศัยฮอร์โมนเพศในการเติบโต · ไม่มีสถานการณ์ใดที่ใช้ฮอร์โมนรักษามะเร็งอัณฑะ เพราะไม่มีเป้าฮอร์โมนให้รักษา และมีวิธีที่หายขาดอยู่แล้ว",
  "E":"การตัดชิ้นเนื้ออัณฑะอีกข้างใช้หา GCNIS ในกลุ่มเสี่ยงสูง ไม่ได้รักษาโรคที่เป็นอยู่และไม่ทำ routine · จะถูกถ้าชาย 28 ปีหลัง orchiectomy จาก seminoma อัณฑะอีกข้างฝ่อ 8 mL และเคยเป็น cryptorchidism ข้างนั้น"},
 trap="คนจำได้ว่า 'มะเร็งอัณฑะต้องเลาะต่อมน้ำเหลือง' เลยเลือก RPLND หรือคิดว่ามะเร็งต้องให้เคมีบำบัดเต็มชุด — ตัวแยกคือ <b>ชนิด seminoma + stage I</b>: radiosensitive พยากรณ์ดีมาก ทางเลือกคือ <b>เฝ้าดู / รังสี / carboplatin</b> ไม่ใช่ผ่าใหญ่",
 summary=["Stage I seminoma หลัง orchiectomy → <b>surveillance / radiotherapy / carboplatin</b> (seminoma radiosensitive)",
  "Relapse ถ้าเฝ้าดูราว 15–20% ส่วนใหญ่ที่ retroperitoneum · อัตรารอดเกือบ 100% ทุกทาง",
  "EAU 2025: <b>surveillance เป็นทางแรก</b> · adjuvant ใช้ <b>carboplatin AUC 7 ×1</b> · ไม่ให้ RT เป็น routine",
  "RT para-aortic 20 Gy ได้ผลดีแต่เสี่ยง <b>มะเร็งทุติยภูมิ</b> และโรคหัวใจระยะยาว",
  "Non-seminoma ต่างกัน: surveillance / RPLND / BEP — <b>ไม่ใช้ RT</b>",
  "สไลด์หน้า 79: SEMINOMA – Surveillance – Radiation – Chemotherapy · ชีทหน้า 28: seminoma ตอบสนองดีมาก จึงไม่ทำ RPLND"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงสไลด์หน้า 79 และ NCCN 2025 ที่ยังให้ RT 20 Gy เป็นทางเลือก · ต่างกันตรงที่ EAU 2025 แนะนำไม่ให้ RT แบบ routine (สงวนไว้เฉพาะรายที่เฝ้าดูไม่ได้และห้ามใช้ยา) · ชีทหน้า 28 ใช้ขนาด 2500–3500 r หน่วยเก่าและสูงกว่าปัจจุบัน",
 mnemonic="<b>'Seminoma = S-R-C (Surveillance, Radiation, Carboplatin)'</b> · ฉายแสงได้เพราะ 'เซมิ-โนมา ไวแสง'",
 guide="EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines: Testicular Cancer 2025; AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023",
 variants=["ชาย 35 ปี stage I seminoma ทำงานต่างจังหวัด มาตรวจตามนัดไม่ได้แน่นอน → carboplatin AUC 7 หนึ่งครั้งแทนการเฝ้าดู",
  "ชาย 29 ปี stage I seminoma อยู่ในโปรแกรมเฝ้าดู 14 เดือน CT พบ para-aortic node 1.8 cm markers ปกติ → RT 30 Gy หรือเคมีบำบัด ตาม stage IIA",
  "ชาย 32 ปี orchiectomy ได้ seminoma แต่ AFP สูง 250 ng/mL → รักษาแบบ non-seminoma เพราะ pure seminoma ไม่สร้าง AFP"])

mk(Q, 162, [79, 's28'],
 stem="A 25-year-old man undergoes left radical inguinal orchiectomy. Pathology shows mixed embryonal carcinoma and teratoma confined to the testis without lymphovascular invasion. Tumor markers normalize after surgery, and staging CT is negative. Which set of options is appropriate for his further management?",
 opts=["Radiotherapy 30 Gy to para-aortic and iliac nodes","Single-cycle carboplatin AUC 7","High-dose chemotherapy with stem-cell rescue","Four cycles of EP chemotherapy","Surveillance, nerve-sparing RPLND, or BEP"],
 interp="ชาย 25 ปี orchiectomy ได้ <b>embryonal carcinoma + teratoma</b> จำกัดในอัณฑะ ไม่มี LVI markers กลับปกติ CT ลบ = <b>clinical stage IA non-seminoma</b> → ถามทางเลือกหลังผ่าตัด หลักคือ non-seminoma <b>ไม่ตอบสนองต่อรังสี</b>",
 why="NSGCT stage I มีโอกาสกลับเป็นซ้ำราว <b>30%</b> ถ้าเฝ้าดู แต่แบ่งตาม <b>lymphovascular invasion (LVI)</b>: ไม่มี LVI (IA) ราว 15% · มี LVI (IB) ราว 50% · ทางเลือก (1) <b>Surveillance</b> = ทางแรกของ IA (2) <b>BEP 1 รอบ</b> ลด relapse เหลือราว 2–3% ใช้ใน IB หรือรายที่ไม่ต้องการเฝ้าดู (3) <b>Nerve-sparing RPLND</b> ได้ทั้งรักษาและ staging ทางพยาธิ มีประโยชน์เมื่อมี teratoma ที่ไม่ตอบสนองต่อยา · <b>ไม่ใช้ RT</b> เพราะ embryonal carcinoma, yolk sac, choriocarcinoma และ teratoma ไม่ไวต่อรังสี ต่างจาก seminoma · ผลสุดท้ายหายขาดเกือบ 99% ทุกทาง · สไลด์หน้า 79 ลายมือใต้ NON-SEMINOMA <b>\"ไม่ response ต่อ RT\"</b>",
 wrong={
  "A":"RT 30 Gy ที่ para-aortic + iliac เป็นทางเลือกของ <b>seminoma stage IIA</b> — non-seminoma ไม่ไวต่อรังสี และ stage I ไม่มีต่อมน้ำเหลืองโต · จะถูกถ้าชาย 36 ปี pure seminoma หลัง orchiectomy markers ปกติ CT พบ para-aortic node 1.6 cm",
  "B":"Carboplatin AUC 7 ครั้งเดียวเป็น adjuvant ของ <b>seminoma</b> stage I — ใน non-seminoma ได้ผลด้อยกว่า BEP จึงไม่ใช้ · จะถูกถ้าชาย 34 ปี pure seminoma stage I ขนาด 5 cm ไม่สะดวกมาตรวจตามนัดเฝ้าดู ต้องการ adjuvant หนึ่งครั้ง",
  "C":"High-dose chemotherapy + autologous stem-cell rescue เป็น salvage ของโรคที่ดื้อ/กลับเป็นซ้ำหลัง cisplatin — เกินจำเป็นมากสำหรับ stage I · จะถูกถ้าชาย 30 ปี NSGCT ที่กลับเป็นซ้ำครั้งที่สองหลังได้ BEP และ TIP แล้ว markers สูงขึ้นอีก",
  "D":"EP 4 รอบใช้กับ <b>metastatic GCT กลุ่มพยากรณ์ดี</b> ที่ห้ามใช้ bleomycin — stage I ไม่มีโรคแพร่กระจาย จึงเกินจำเป็น · จะถูกถ้าชาย 40 ปีสูบบุหรี่จัด มี COPD เป็น NSGCT แพร่ไปปอด AFP 400 ng/mL hCG ปกติ LDH ปกติ (good risk ห้าม bleomycin)"},
 trap="เห็นคำว่ามะเร็งอัณฑะแล้วจำว่า 'ฉายแสงได้ผลดี' จาก seminoma จึงเลือก RT — ตัวแยกคือ <b>ชนิด</b>: มี embryonal carcinoma/teratoma = non-seminoma <b>ไม่ใช้ RT</b> · และ stage I ไม่ต้องใช้ยาเต็มชุดแบบระยะแพร่กระจาย",
 summary=["Stage I non-seminoma → <b>surveillance / nerve-sparing RPLND / BEP</b> — ไม่ใช้ RT",
  "Relapse ถ้าเฝ้าดู: <b>ไม่มี LVI ~15% · มี LVI ~50%</b> → LVI เป็นตัวแบ่งความเสี่ยงหลัก",
  "IA → surveillance เป็นทางแรก · IB → <b>BEP 1 รอบ</b> หรือ surveillance (EAU 2025)",
  "RPLND: staging ทางพยาธิ + เอา teratoma ออก · EAU สงวนไว้รายที่ไม่รับเคมีและไม่เฝ้าดู",
  "ส่วนประกอบใดก็ได้ที่ไม่ใช่ seminoma หรือ AFP สูง → รักษาแบบ non-seminoma",
  "สไลด์หน้า 79: NON-SEMINOMA – Surveillance – RPLND – Chemotherapy · ลายมือ \"ไม่ response ต่อ RT\""],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงสไลด์หน้า 79 และ NCCN 2025 · EAU 2025 เน้น surveillance หรือ BEP 1 รอบ และจำกัด RPLND ไว้รายที่ไม่รับทั้งเคมีและการเฝ้าดู · ชีทหน้า 28 ว่า RT 4000–5000 r ใน non-seminoma ได้ผลไม่ยิ่งหย่อนกว่าผ่าตัด — ปัจจุบันไม่ใช้แล้ว",
 mnemonic="<b>'Non-seminoma = S-R-B (Surveillance, RPLND, BEP) — ไม่มี R ของ Radiation'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines: Testicular Cancer 2025; AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023",
 variants=["ชาย 22 ปี NSGCT stage I มี lymphovascular invasion ต้องการลดโอกาสกลับเป็นซ้ำ → BEP 1 รอบ",
  "ชาย 27 ปี stage I NSGCT ที่เฝ้าดู 8 เดือน AFP เพิ่มเป็น 90 ng/mL CT ยังไม่พบก้อน → ถือเป็นโรคกลับ ให้ BEP ตามกลุ่มความเสี่ยง",
  "ชาย 31 ปี orchiectomy ได้ pure teratoma markers ปกติ CT พบ retroperitoneal node 2 cm → RPLND เพราะ teratoma ไม่ตอบสนองต่อเคมีบำบัด"])

mk(Q, 163, [79, 's28'],
 stem="A 28-year-old man had a right radical orchiectomy showing a mixed germ cell tumor composed of 60% seminoma with embryonal carcinoma and teratoma. He received three cycles of BEP for retroperitoneal metastases. His AFP and hCG have normalized, but CT shows a 3-cm residual para-aortic mass. What is the most appropriate next step?",
 opts=["Observation with serial markers and CT","FDG PET-CT to assess for viable tumor","Retroperitoneal radiotherapy 30 Gy","Post-chemotherapy RPLND","Salvage chemotherapy with the TIP regimen"],
 interp="ชาย 28 ปี <b>mixed GCT</b> (seminoma 60% + embryonal + teratoma) ได้ BEP 3 รอบ markers ปกติแล้ว แต่ยังมี <b>ก้อนค้าง 3 cm ที่ retroperitoneum</b> → ถามขั้นต่อไป ต้องรู้ว่า mixed = รักษาแบบ <b>non-seminoma</b>",
 why="GCT ที่มีส่วนประกอบ non-seminoma แม้แต่ส่วนน้อย ให้ <b>รักษาแบบ NSGCT ทั้งหมด</b> · หลังเคมีบำบัดที่ markers ปกติแล้ว ก้อนค้าง <b>&gt;1 cm ต้องผ่าตัดออก (post-chemotherapy RPLND)</b> เพราะเนื้อในก้อนเดาจากภาพไม่ได้: เนื้อตาย/พังผืดราว 40–50% · <b>teratoma ราว 35–40%</b> · มะเร็งที่ยังมีชีวิตราว 10% — teratoma ไม่ตอบสนองต่อยาและรังสี โตต่อได้ (growing teratoma) หรือแปลงเป็นมะเร็งชนิดอื่น จึงต้องตัดออกให้หมด · PET ไม่ช่วยใน NSGCT เพราะ teratoma ไม่จับ FDG · RT ไม่มีบทบาทใน non-seminoma · ถ้า markers สูงขึ้นอีกจึงเปลี่ยนเป็น salvage chemo · สไลด์หน้า 79 ลายมือท้าย RPLND <b>\"— ทำน้อยลง ∵ CMT แล้วก้อนเล็กลง\"</b>",
 wrong={
  "A":"เฝ้าดูใช้กับ <b>seminoma</b> ที่ก้อนค้างไม่เกิน 3 cm หรือ NSGCT ที่ก้อนค้างไม่เกิน 1 cm — ก้อน 3 cm ใน NSGCT อาจมี teratoma/มะเร็งเหลือ · จะถูกถ้าชาย 34 ปี pure seminoma หลัง BEP 3 รอบ markers ปกติ CT เหลือก้อน 2 cm ที่ retroperitoneum",
  "B":"FDG-PET/CT ใช้กับ <b>seminoma ที่ก้อนค้าง &gt;3 cm</b> (ทำหลังเคมีอย่างน้อย 2 เดือน) — ใน NSGCT PET แยก teratoma ไม่ได้ ผลลบก็ยังต้องผ่า · จะถูกถ้าชาย 39 ปี pure seminoma หลัง BEP markers ปกติ CT เหลือก้อน 5 cm ที่ para-aortic",
  "C":"RT 30 Gy ใช้กับ <b>seminoma stage IIA</b> ที่ยังไม่เคยรักษา — ก้อนนี้มี non-seminoma และ teratoma ที่ไม่ไวต่อรังสี · จะถูกถ้าชาย 37 ปี pure seminoma หลัง orchiectomy markers ปกติ CT พบ para-aortic node 1.8 cm ยังไม่ได้รับการรักษาใด",
  "E":"TIP (paclitaxel, ifosfamide, cisplatin) เป็น <b>salvage</b> เมื่อโรคกลับหรือ markers สูงขึ้นหลัง BEP — markers ปกติแล้วไม่มีหลักฐานโรคดื้อยา · จะถูกถ้าชาย 30 ปี NSGCT หลัง BEP 3 รอบ AFP ลดแล้วกลับสูงขึ้นสองครั้งติด มีก้อนใหม่ในปอด"},
 trap="เห็น <b>seminoma 60%</b> แล้วคิดว่าเป็นโรคไวต่อรังสี จึงเลือก RT หรือ PET แบบ seminoma — แต่มีส่วน non-seminoma อยู่ = <b>รักษาแบบ NSGCT</b> ก้อนค้าง &gt;1 cm + markers ปกติ = RPLND",
 summary=["NSGCT หลังเคมี markers ปกติ + <b>ก้อนค้าง &gt;1 cm → post-chemotherapy RPLND</b>",
  "Mixed GCT ที่มี non-seminoma ใด ๆ หรือ AFP สูง = <b>รักษาแบบ NSGCT</b>",
  "เนื้อในก้อนค้าง: เนื้อตาย ~40–50% · <b>teratoma ~35–40%</b> · มะเร็งมีชีวิต ~10% — ภาพแยกไม่ได้",
  "Teratoma ไม่ตอบสนองต่อยา/รังสี → growing teratoma, malignant transformation",
  "Seminoma ก้อนค้าง: ≤3 cm เฝ้าดู · &gt;3 cm ทำ <b>PET หลังเคมี ≥2 เดือน</b>",
  "Markers สูงขึ้นหลัง BEP → salvage chemo (TIP) ไม่ใช่ผ่าตัดก่อน",
  "สไลด์หน้า 79 ลายมือ: RPLND \"ทำน้อยลง ∵ CMT แล้วก้อนเล็กลง\""],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — EAU 2025 และ NCCN 2025 ให้ผ่าก้อนค้าง &gt;1 cm ใน NSGCT ที่ markers ปกติ · ลายมือสไลด์หน้า 79 ว่า RPLND ทำน้อยลง ถูกสำหรับ primary RPLND แต่ post-chemo RPLND ยังจำเป็น · ชีทหน้า 28 ให้เคมีตามด้วยรังสีใน stage IIB ซึ่งเลิกใช้แล้ว",
 mnemonic="<b>'NSGCT ก้อนค้างเกิน 1 ซม. = ผ่า · Seminoma ก้อนค้างเกิน 3 ซม. = PET'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines: Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Surgery of testicular tumors",
 variants=["ชาย 24 ปี NSGCT หลัง BEP markers ปกติ CT ไม่มีก้อนค้างเลย → เฝ้าดูด้วย markers และ CT ไม่ต้องผ่า",
  "ชาย 29 ปี NSGCT หลังเคมี markers ปกติ ก้อน retroperitoneum โตขึ้นเรื่อย ๆ → growing teratoma syndrome ต้องผ่าตัดออก ไม่ใช่ให้ยาเพิ่ม",
  "ชาย 33 ปี pure seminoma หลังเคมีก้อนค้าง 4 cm PET หลัง 2 เดือนเป็นลบ → เฝ้าดูต่อ เพราะ NPV ของ PET สูงกว่า 90%"])

save(Q, OUT)

mk(Q, 164, [80, 's27'],
 stem="A 29-year-old man underwent bilateral full-template retroperitoneal lymph node dissection for nonseminomatous germ cell tumor 3 months ago. He now reports normal erections and orgasm but no fluid at ejaculation. Urinalysis after orgasm shows numerous spermatozoa. Which complication best explains his symptom?",
 opts=["Injury to pelvic parasympathetic nerves causing erectile failure","Hypogonadism from testosterone deficiency","Obstruction of the ejaculatory ducts","Chylous ascites from lymphatic leakage","Sympathetic nerve injury with ejaculatory dysfunction"],
 interp="ชาย 29 ปีหลัง <b>full-template RPLND</b> แข็งตัวและถึงจุดสุดยอดปกติแต่<b>ไม่มีน้ำอสุจิออก</b> พบอสุจิในปัสสาวะหลังหลั่ง = หลั่งย้อนเข้ากระเพาะปัสสาวะ → ถามภาวะแทรกซ้อนที่อธิบายอาการ ต้องรู้ว่าประสาทใดคุมการหลั่ง",
 why="การหลั่งมี 2 ขั้น: <b>emission</b> (vas, seminal vesicle, prostate บีบน้ำอสุจิเข้า posterior urethra) และ<b>ปิด bladder neck</b> — ทั้งคู่คุมโดย <b>sympathetic</b> ใยประสาทจาก <b>T12–L3</b> ที่วิ่งผ่าน sympathetic chain และ <b>hypogastric plexus</b> รอบ aorta/IVC พอดีกับขอบเขตการเลาะ RPLND · ตัดเสียหาย → <b>anejaculation</b> (ไม่มี emission) หรือ <b>retrograde ejaculation</b> (พบอสุจิในปัสสาวะหลังหลั่ง) ทำให้มีบุตรยาก · การแข็งตัวคุมโดย parasympathetic S2–S4 ในเชิงกรานจึงปกติ · ป้องกันด้วย <b>nerve-sparing / template RPLND</b> ซึ่งคงการหลั่งได้มากกว่า 90% ในมือผู้ชำนาญ และ<b>เก็บอสุจิแช่แข็งก่อนรักษา</b> · รักษาด้วย sympathomimetic (pseudoephedrine, imipramine) หรือเก็บอสุจิจากปัสสาวะ · ชีทหน้า 27 <b>\"มีปัญหาเกี่ยวกับการหลั่งน้ำอสุจิด้วย\"</b>",
 wrong={
  "A":"Pelvic parasympathetic (nervi erigentes S2–S4) คุมการแข็งตัว อยู่ในเชิงกราน ไม่อยู่ในขอบเขต RPLND — โจทย์แข็งตัวปกติ · จะถูกถ้าชาย 64 ปีหลัง abdominoperineal resection จาก CA rectum แข็งตัวไม่ได้ ทั้งที่ความต้องการและฮอร์โมนปกติ",
  "B":"Hypogonadism ทำให้ความต้องการลด อ่อนเพลีย น้ำอสุจิลด แต่ไม่ทำให้อสุจิไปอยู่ในปัสสาวะ และ RPLND ไม่ทำลายอัณฑะ · จะถูกถ้าชาย 35 ปีหลัง orchiectomy ข้างหนึ่ง อัณฑะที่เหลือฝ่อ ความต้องการทางเพศลด testosterone ต่ำ LH สูง",
  "C":"Ejaculatory duct obstruction ทำให้น้ำอสุจิน้อย เป็นกรด ไม่มีอสุจิ fructose ต่ำ — แต่ไม่มีอสุจิในปัสสาวะหลังหลั่ง · จะถูกถ้าชาย 32 ปีมีบุตรยาก น้ำอสุจิ 0.6 mL pH 6.8 ไม่มีอสุจิ TRUS พบ seminal vesicle ขยายและ midline prostatic cyst",
  "D":"Chylous ascites เป็นภาวะแทรกซ้อนจริงของ RPLND (น้ำเหลืองรั่วจาก cisterna chyli) แต่ทำให้ท้องอืดโต ไม่เกี่ยวกับการหลั่ง · จะถูกถ้าชาย 27 ปีหลัง RPLND 3 สัปดาห์ท้องโตขึ้นเรื่อย ๆ เจาะได้น้ำขุ่นขาว triglyceride สูงกว่า 110 mg/dL"},
 trap="เห็นปัญหาทางเพศหลังผ่าตัดใหญ่แล้วนึกถึงการแข็งตัวไม่ได้แบบหลังผ่าเชิงกราน — ตัวแยกคือ <b>แข็งตัวปกติแต่ไม่มีน้ำอสุจิ</b> + อสุจิในปัสสาวะ = ปัญหา <b>sympathetic (T12–L3)</b> ที่ถูกเลาะใน retroperitoneum",
 summary=["หลัง RPLND ไม่มีน้ำอสุจิ แต่แข็งตัวปกติ = <b>sympathetic injury → ejaculatory dysfunction</b>",
  "Emission + ปิด bladder neck = <b>sympathetic T12–L3</b> ผ่าน hypogastric plexus · แข็งตัว = parasympathetic S2–S4",
  "Anejaculation = ไม่มี emission · <b>retrograde</b> = พบอสุจิในปัสสาวะหลังหลั่ง",
  "ป้องกัน: <b>nerve-sparing / template RPLND</b> + <b>sperm banking</b> ก่อนรักษาทุกราย",
  "รักษา: pseudoephedrine, imipramine · เก็บอสุจิจากปัสสาวะทำ ART",
  "ภาวะแทรกซ้อนอื่นของ RPLND: chylous ascites, ลำไส้อุดตัน, บาดเจ็บหลอดเลือดใหญ่/ท่อไต",
  "ชีทหน้า 27: RPLND ใช้เวลามาก และมีปัญหาเกี่ยวกับการหลั่งน้ำอสุจิ"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงชีทหน้า 27 และ EAU 2025 ที่ระบุ ejaculatory dysfunction เป็นภาวะแทรกซ้อนหลักของ RPLND · ชีทหน้า 27 เป็นยุค full bilateral dissection ปัจจุบันใช้ nerve-sparing/template RPLND ที่คงการหลั่งได้เกือบทุกราย และเก็บอสุจิก่อน",
 mnemonic="<b>'Point and Shoot' — Parasympathetic = Point (แข็งตัว) · Sympathetic = Shoot (หลั่ง)</b> · RPLND เลาะโดน Shoot",
 guide="EAU Guidelines on Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Surgery of testicular tumors; NCCN Guidelines: Testicular Cancer 2025",
 variants=["ชาย 55 ปีเบาหวานมานาน 20 ปี ถึงจุดสุดยอดแต่ไม่มีน้ำอสุจิ พบอสุจิในปัสสาวะ → retrograde ejaculation จาก autonomic neuropathy",
  "ชาย 68 ปีหลัง TURP หลั่งแห้ง → retrograde ejaculation จาก bladder neck ถูกตัด ไม่ใช่เส้นประสาทเสีย",
  "ชาย 23 ปีมะเร็งอัณฑะก่อนเริ่ม BEP และ RPLND → เก็บอสุจิแช่แข็งก่อนเริ่มการรักษา"])

mk(Q, 165, ['s27'],
 stem="A 27-year-old man with testicular seminoma has enlarged retroperitoneal nodes, normal markers, and clear chest CT. Clinical stage?",
 opts=["Stage 0","Stage I","Stage II","Stage III","Stage IV"],
 interp="ชาย 27 ปี seminoma มี<b>ต่อมน้ำเหลือง retroperitoneum โต</b> markers ปกติ CT ทรวงอกปกติ = ลามถึง regional nodes ยังไม่เกินกระบังลม → ถาม stage ต้องรู้ว่า regional nodes ของอัณฑะอยู่ที่ไหน",
 why="ต่อมน้ำเหลืองอัณฑะเดินตาม gonadal vessels ไปที่ <b>retroperitoneum (para-aortic/interaortocaval) ระดับขั้วไต</b> — ไม่ใช่ขาหนีบ จึงถือเป็น regional nodes · AJCC 8th: <b>stage I</b> จำกัดในอัณฑะ (N0 M0) · <b>stage II</b> = regional nodes โต N1–N3 ไม่มี M โดย markers S0–S1 (IIA ≤2 cm · IIB &gt;2–5 cm · IIC &gt;5 cm) · <b>stage III</b> = non-regional nodes/ปอด (M1a) หรืออวัยวะอื่น (M1b) หรือ markers สูงมาก S2–S3 แม้ไม่มีก้อนที่อื่น · stage 0 = GCNIS · <b>ไม่มี stage IV</b> ในมะเร็งอัณฑะ · ผู้ป่วยในโจทย์ markers ปกติ CT ทรวงอกปกติ = <b>stage II</b> · ชีทหน้า 27 <b>\"stage II มีมะเร็งแพร่ไปสู่ retroperitoneal nodes\"</b>",
 wrong={
  "A":"Stage 0 = <b>GCNIS (pTis)</b> เซลล์ผิดปกติยังอยู่ใน seminiferous tubules ไม่มีก้อนรุกราน ไม่มีต่อมน้ำเหลือง · จะถูกถ้าชาย 30 ปีมีบุตรยาก biopsy อัณฑะพบ germ cell neoplasia in situ CT และ markers ปกติ",
  "B":"Stage I = มะเร็งจำกัดในอัณฑะ ไม่มีต่อมน้ำเหลืองหรือการกระจาย — ผู้ป่วยในโจทย์มีต่อมน้ำเหลือง retroperitoneum โต จึงเกินระยะนี้ · จะถูกถ้าชาย 31 ปี seminoma หลัง orchiectomy markers ปกติ CT ช่องท้องและทรวงอกไม่พบต่อมน้ำเหลืองโต",
  "D":"Stage III = กระจาย<b>เหนือกระบังลม</b> non-regional nodes ปอด อวัยวะอื่น หรือ markers สูงมาก — ผู้ป่วยในโจทย์ CT ทรวงอกปกติ markers ปกติ · จะถูกถ้าชาย 26 ปี seminoma มีต่อมน้ำเหลือง retroperitoneum โตร่วมกับก้อนหลายก้อนในปอด",
  "E":"มะเร็งอัณฑะตาม AJCC/UICC แบ่งถึง <b>stage III</b> เท่านั้น (IIIA–IIIC ครอบคลุมการกระจายไกลทุกแบบ) · ไม่มีสถานการณ์ใดที่มะเร็งอัณฑะเป็น stage IV เพราะระบบ staging ไม่มีระยะนี้ ต่างจากมะเร็งส่วนใหญ่"},
 trap="คนที่ชินกับมะเร็งอื่นจะคิดว่าต่อมน้ำเหลืองในช่องท้องคือ 'กระจายไกล' เลยเลือก III หรือ IV — แต่ <b>retroperitoneum = regional nodes</b> ของอัณฑะ ตามเส้นทาง gonadal vessels = <b>stage II</b> · ขาหนีบไม่ใช่ทางระบายหลัก",
 summary=["Testis: retroperitoneal nodes โต + markers ปกติ + ไม่มีโรคเหนือกระบังลม = <b>stage II</b>",
  "Regional nodes ของอัณฑะ = <b>para-aortic/interaortocaval ระดับขั้วไต</b> ตาม gonadal vessels",
  "Stage II แบ่งตามขนาดต่อม: <b>IIA ≤2 cm · IIB &gt;2–5 cm · IIC &gt;5 cm</b> (AJCC 8th)",
  "Stage III = M1a non-regional nodes/ปอด · M1b อวัยวะอื่น · หรือ markers S2–S3",
  "Stage 0 = GCNIS · <b>ไม่มี stage IV</b>",
  "ชีทหน้า 27 แบ่ง I อยู่ในอัณฑะ · II retroperitoneal nodes · III เหนือกระบังลม/อวัยวะอื่น"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — หลักแบ่ง 3 ระยะในชีทหน้า 27 ตรงกับ AJCC 8th และ EAU 2025 · แต่ชีทแบ่ง IIA/IIB ที่ 10 ซม. เป็นเกณฑ์เก่า ปัจจุบันใช้ 2 และ 5 ซม. (IIA/IIB/IIC) และรวมระดับ markers (S) ด้วย ต่อมโตร่วมกับ markers สูงมากจึงเป็น stage III",
 mnemonic="<b>'1 อัณฑะ · 2 หลังท้อง · 3 ข้ามกระบังลม'</b> · ไม่มีสี่",
 guide="AJCC Cancer Staging Manual 8th ed. (2017) — Testis; EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines: Testicular Cancer 2025",
 variants=["ชาย 25 ปี NSGCT หลัง orchiectomy CT พบ para-aortic node 1.5 cm markers ปกติ → stage IIA",
  "ชาย 30 ปี NSGCT มี retroperitoneal node 3 cm แต่ hCG หลังผ่าตัด 80,000 IU/L → stage IIIC เพราะ markers ระดับ S3",
  "ชาย 34 ปี seminoma เคยผ่าตัดถุงอัณฑะมาก่อน คลำได้ต่อมน้ำเหลืองขาหนีบโต → สงสัยกระจายทางขาหนีบเพราะทางระบายเปลี่ยน"])

mk(Q, 166, ['s28'],
 stem="A 24-year-old man undergoes left orchiectomy for embryonal carcinoma. Postoperative AFP is 600 ng/mL, hCG is 1,500 IU/L, and LDH is normal. CT shows 4-cm retroperitoneal nodes and several lung nodules without other visceral metastasis. Which chemotherapy regimen is standard first-line treatment?",
 opts=["Cisplatin, vinblastine, and bleomycin","Bleomycin, etoposide, and cisplatin","Gemcitabine and cisplatin","Vincristine, dactinomycin, and doxorubicin","Single-agent carboplatin"],
 interp="ชาย 24 ปี embryonal carcinoma กระจาย<b>ต่อมน้ำเหลือง retroperitoneum + ปอด</b> markers ต่ำกว่าเกณฑ์กลุ่มเสี่ยงสูง ไม่มี visceral mets อื่น = <b>NSGCT กลุ่มพยากรณ์ดี (IGCCCG)</b> → ถามเคมีบำบัดมาตรฐานลำดับแรก",
 why="Metastatic GCT แบ่งกลุ่มตาม <b>IGCCCG</b>: NSGCT <b>good risk</b> = primary ที่อัณฑะ/retroperitoneum ไม่มี non-pulmonary visceral mets และ <b>AFP &lt;1,000 ng/mL, hCG &lt;5,000 IU/L, LDH &lt;1.5×ULN</b> → ผู้ป่วยในโจทย์เข้าเกณฑ์ · มาตรฐานคือ <b>BEP</b> (bleomycin 30 units วันที่ 1, 8, 15 · etoposide 100 mg/m² วันที่ 1–5 · cisplatin 20 mg/m² วันที่ 1–5 ทุก 21 วัน) <b>3 รอบ</b> ใน good risk · <b>4 รอบ</b> ใน intermediate/poor · ถ้าห้าม bleomycin ใช้ EP 4 รอบ หรือ VIP · อัตรารอด 5 ปีกลุ่ม good risk ราว 95% · BEP เข้ามาแทน PVB เพราะ etoposide ได้ผลเท่ากันแต่พิษต่อประสาทน้อยกว่า vinblastine · ชีทหน้า 28 <b>\"cisplatinum + bleomycin + vinblastine\"</b>",
 wrong={
  "A":"PVB (cisplatin, vinblastine, bleomycin) เป็นสูตรยุค 1970s ที่ชีทเขียน — ถูกแทนด้วย BEP เพราะได้ผลเท่ากันแต่พิษต่อประสาท/ลำไส้จาก vinblastine น้อยกว่า · ไม่มีสถานการณ์ใดในปัจจุบันที่ PVB เป็นสูตรมาตรฐานลำดับแรกของมะเร็งอัณฑะ",
  "C":"Gemcitabine + cisplatin เป็นเคมีของ<b>มะเร็งเยื่อบุทางเดินปัสสาวะ</b> ไม่ใช้กับ germ cell tumor · จะถูกถ้าชาย 66 ปี muscle-invasive urothelial carcinoma cT2N0 ไตทำงานดีพอรับ cisplatin ก่อนทำ radical cystectomy",
  "D":"Vincristine + dactinomycin + doxorubicin เป็นเคมีของ <b>Wilms tumor</b> ระยะสูง ไม่ใช้กับ germ cell tumor ผู้ใหญ่ · จะถูกถ้าเด็ก 3 ปีก้อนท้อง ผ่าตัดได้ favorable histology Wilms tumor ที่มี tumor spill (stage III)",
  "E":"Carboplatin ตัวเดียว (AUC 7 หนึ่งครั้ง) เป็น adjuvant ของ <b>seminoma stage I</b> — ไม่พอสำหรับ NSGCT ระยะแพร่กระจาย · จะถูกถ้าชาย 35 ปี pure seminoma stage I หลัง orchiectomy ที่ต้องการ adjuvant แทนการเฝ้าดู"},
 trap="ชีทเขียน cisplatin + bleomycin + vinblastine ซึ่งมียาซ้ำกับ BEP สองตัว จึงหลอกได้ง่าย — ตัวแยกคือยาตัวที่สาม: ปัจจุบันใช้ <b>etoposide แทน vinblastine</b> · จำ BEP 3 รอบ good risk / 4 รอบ intermediate-poor",
 summary=["Metastatic GCT มาตรฐานลำดับแรก = <b>BEP (bleomycin, etoposide, cisplatin)</b>",
  "IGCCCG NSGCT good risk: <b>AFP &lt;1,000 · hCG &lt;5,000 IU/L · LDH &lt;1.5×ULN</b> · ไม่มี non-pulmonary visceral mets",
  "Good risk → <b>BEP 3 รอบ</b> (หรือ EP 4 รอบถ้าห้าม bleomycin) · intermediate/poor → BEP 4 รอบ",
  "Bleomycin → พิษปอด: ตรวจ PFT ระวังผู้สูบบุหรี่/ไตเสื่อม · ทางเลือก VIP",
  "Cisplatin → พิษไต หู ประสาท · หลังเคมีมีก้อนค้าง NSGCT &gt;1 cm → RPLND",
  "ชีทหน้า 28 ใช้ cisplatinum + bleomycin + vinblastine (PVB) ซึ่งเป็นสูตรเก่า"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — BEP เป็นมาตรฐานตาม EAU 2025 และ NCCN 2025 · ชีทหน้า 28 ใช้ PVB และ vinblastine + actinomycin D + cyclophosphamide ซึ่งเลิกใช้แล้ว และแนะนำให้เคมีร่วมกับรังสีใน non-seminoma ซึ่งไม่ใช้ในปัจจุบัน",
 mnemonic="<b>'BEP = Bleomycin-Etoposide-Platinum · 3 รอบ Good · 4 รอบ ที่เหลือ'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines: Testicular Cancer 2025; IGCCCG Update Consortium, J Clin Oncol 2021 (prognostic classification)",
 variants=["ชาย 29 ปี NSGCT มี liver metastasis → IGCCCG poor risk ได้ BEP 4 รอบ",
  "ชาย 45 ปี metastatic seminoma ที่มี mets ในปอดอย่างเดียว markers ปกติ → good risk ได้ BEP 3 รอบ",
  "ชาย 38 ปี metastatic NSGCT DLCO ต่ำจากโรคปอดเรื้อรัง → VIP 4 รอบแทน BEP เพื่อเลี่ยงพิษปอดจาก bleomycin"])
save(Q, OUT)

mk(Q, 167, [82, 's24'],
 stem="A 60-year-old man who was never circumcised has had a non-retractable foreskin since adolescence and poor genital hygiene. He presents with a 4-month history of a painless cauliflower-like mass on the glans penis. Which factor is most strongly associated with the development of his lesion?",
 opts=["Occupational exposure to aromatic amine dyes","Undescended testis in childhood","Obesity and hypertension","Phimosis with chronic poor hygiene","Schistosoma haematobium infection"],
 interp="ชาย 60 ปี<b>ไม่เคยขลิบ หนังหุ้มเปิดไม่ได้ (phimosis) สุขอนามัยไม่ดี</b> มีก้อนกะหล่ำไม่เจ็บที่ glans 4 เดือน = นึกถึง <b>penile SCC</b> → ถามปัจจัยเสี่ยงที่สัมพันธ์มากที่สุด หลักคือการอักเสบเรื้อรังใต้หนังหุ้ม",
 why="Penile SCC เกิดจาก<b>การอักเสบเรื้อรังของเยื่อบุ glans และหนังหุ้มด้านใน</b> — เมื่อหนังหุ้มเปิดไม่ได้ <b>smegma</b> และเชื้อสะสม ระคายเคืองนานหลายปี (balanoposthitis ซ้ำ) จนเยื่อบุเปลี่ยนเป็นมะเร็ง · <b>phimosis</b> เป็นปัจจัยเสี่ยงที่เด่นที่สุดของ invasive penile cancer และพบร่วมในผู้ป่วยจำนวนมาก · หลักฐานกลับด้าน: <b>ขลิบตั้งแต่แรกเกิดลดความเสี่ยง</b> (OR ราว 0.4 ตาม EAU) ส่วนใหญ่เพราะป้องกัน phimosis ขณะที่ขลิบตอนโตไม่ได้ป้องกันเท่า · ปัจจัยอื่น: <b>HPV</b> (16, 18), สูบบุหรี่, lichen sclerosus, PUVA, ฐานะเศรษฐกิจต่ำ · โรคนี้พบน้อยในตะวันตกแต่พบบ่อยกว่าในประเทศกำลังพัฒนารวมถึงไทย · สไลด์หน้า 82 <b>\"Chronic infection/ inflammation · Poor hygiene · Phimosis\"</b>",
 wrong={
  "A":"Aromatic amines (benzidine, 2-naphthylamine) จากสีย้อมเป็นปัจจัยเสี่ยงของ <b>urothelial carcinoma</b> ของกระเพาะปัสสาวะ ไม่ใช่มะเร็งองคชาต · จะถูกถ้าชาย 58 ปีทำงานโรงงานย้อมผ้า 30 ปี ปัสสาวะเป็นเลือดไม่เจ็บ cystoscopy พบ papillary tumor",
  "B":"Cryptorchidism เพิ่มความเสี่ยง <b>testicular germ cell tumor</b> ราว 4–6 เท่า ไม่เกี่ยวกับมะเร็งที่ glans · จะถูกถ้าชาย 28 ปีเคยผ่าตัด orchiopexy ตอน 9 ขวบ คลำได้ก้อนแข็งไม่เจ็บในอัณฑะข้างนั้น ส่องไฟไม่ผ่าน",
  "C":"อ้วนและความดันโลหิตสูง (ร่วมกับสูบบุหรี่) เป็นปัจจัยเสี่ยงหลักของ <b>renal cell carcinoma</b> · จะถูกถ้าชาย 62 ปี BMI 34 เป็นความดันสูงมา 15 ปี ตรวจพบก้อนทึบที่ไต 5 cm บังเอิญจาก ultrasound",
  "E":"Schistosoma haematobium ทำให้กระเพาะปัสสาวะอักเสบเรื้อรัง เสี่ยง <b>SCC ของกระเพาะปัสสาวะ</b> ไม่ใช่ขององคชาต · จะถูกถ้าชาย 45 ปีชาวอียิปต์ ปัสสาวะเป็นเลือดเรื้อรังตั้งแต่เด็ก cystoscopy พบก้อนในกระเพาะปัสสาวะ ชิ้นเนื้อพบไข่พยาธิ"},
 trap="เห็นคำว่า squamous แล้วนึกถึง Schistosoma ที่ทำให้ SCC ของกระเพาะปัสสาวะ หรือคิดถึงปัจจัยเสี่ยงมะเร็งระบบปัสสาวะทั่วไป — ตัวแยกคือ<b>ตำแหน่งที่ glans + ไม่เคยขลิบ + phimosis + สกปรก</b> = การอักเสบเรื้อรังใต้หนังหุ้ม",
 summary=["Penile SCC: ปัจจัยเสี่ยงเด่นสุด = <b>phimosis + poor hygiene → smegma + chronic inflammation</b>",
  "<b>ขลิบตั้งแต่แรกเกิดลดความเสี่ยง</b> (OR ราว 0.4) · ขลิบตอนโตป้องกันได้น้อยกว่า",
  "ปัจจัยอื่น: <b>HPV 16, 18</b> · สูบบุหรี่ · lichen sclerosus · PUVA · ฐานะต่ำ",
  "พบน้อยในตะวันตก (ราว 0.5–1 ต่อแสนชาย) แต่พบมากขึ้นในประเทศกำลังพัฒนา",
  "เทียบมะเร็งอื่น: aromatic amines/บุหรี่ → bladder · Schistosoma → bladder SCC · cryptorchidism → testis · อ้วน/ความดัน → RCC",
  "สไลด์หน้า 82: Etiology — Chronic infection/ inflammation · Poor hygiene · Phimosis · HPV 16, 18"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงสไลด์หน้า 82 และ EAU-ASCO 2023 ที่ระบุ phimosis สัมพันธ์กับ invasive cancer ชัดเจน · ชีทหน้า 24 ว่าไทยพบเป็นอันดับ 3 ของมะเร็งระบบปัสสาวะสืบพันธุ์เป็นข้อมูลเก่า ควรจำแค่ว่าพบบ่อยกว่าตะวันตก",
 mnemonic="<b>'หนังไม่เปิด–ไม่ล้าง–อักเสบนาน = มะเร็งหัวองคชาต'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the penis",
 variants=["ชาย 40 ปีหนังหุ้มเปิดไม่ได้ balanoposthitis ซ้ำปีละหลายครั้ง → ขลิบ เพื่อหยุดการอักเสบเรื้อรังและเปิดให้ตรวจ glans ได้",
  "ชาย 55 ปี lichen sclerosus ที่ glans มา 10 ปี มีแผ่นขาวแข็งตัวหนาขึ้น → biopsy หา SCC ชนิด HPV-independent",
  "ชาย 50 ปีเคยรักษา psoriasis ด้วย PUVA หลายรอบ ไม่ได้ปิดอวัยวะเพศ → เสี่ยง penile SCC ต้องตรวจองคชาตระหว่างติดตาม"])

mk(Q, 168, [82],
 stem="A 58-year-old uncircumcised man has a biopsy-proven squamous cell carcinoma of the glans. Which virus is most implicated?",
 opts=["Epstein-Barr virus","Hepatitis B virus","Human herpesvirus 8","Human papillomavirus","Human T-lymphotropic virus 1"],
 interp="ชาย 58 ปีไม่ได้ขลิบ มี <b>SCC ที่ glans</b> ยืนยันด้วยชิ้นเนื้อ → ถามไวรัสที่สัมพันธ์กับมะเร็งนี้มากที่สุด หลักเดียวกับ <b>มะเร็งปากมดลูก</b> คือ SCC ของเยื่อบุอวัยวะเพศ",
 why="<b>HPV ชนิดเสี่ยงสูง</b> พบ DNA ในมะเร็งองคชาตราว <b>50%</b> (systematic review ที่ EAU อ้างราว 51%) โดย <b>HPV16</b> พบมากสุด (ราว 2 ใน 3 ของราย HPV+) รองลงมา 18 · กลไกเหมือน CA cervix: oncoprotein <b>E6 ทำลาย p53 · E7 ยับยั้ง Rb</b> → เซลล์แบ่งตัวไม่หยุด · WHO 2022 แบ่ง penile SCC เป็น <b>HPV-associated</b> (basaloid, warty — ใช้ <b>p16</b> เป็นตัวบ่งชี้) กับ <b>HPV-independent</b> (usual keratinizing — สัมพันธ์ lichen sclerosus และการอักเสบเรื้อรัง) · การมี condyloma acuminata ก็เป็นปัจจัยเสี่ยง · วัคซีน HPV ในชายจึงอาจช่วยป้องกัน · สไลด์หน้า 82 <b>\"HPV infection : type 16, 18\"</b> ลายมือ <b>\"~CA cervix\"</b>",
 wrong={
  "A":"EBV สัมพันธ์กับ <b>nasopharyngeal carcinoma</b> ชนิด undifferentiated, Burkitt และ Hodgkin lymphoma ไม่ใช่ SCC ขององคชาต · จะถูกถ้าชาย 45 ปีชาวจีนตอนใต้ มีก้อนที่คอและเลือดกำเดาไหล biopsy โพรงหลังจมูกได้ undifferentiated carcinoma",
  "B":"HBV ทำให้ตับอักเสบเรื้อรังและเป็นสาเหตุหลักของ <b>hepatocellular carcinoma</b> · จะถูกถ้าชาย 52 ปี HBsAg บวกมานาน มีก้อนในตับ 4 cm ที่ CT มี arterial enhancement และ washout",
  "C":"HHV-8 เป็นสาเหตุของ <b>Kaposi sarcoma</b> ซึ่งเกิดที่องคชาตได้ในผู้ติดเชื้อ HIV แต่เป็นรอยโรคหลอดเลือดสีม่วง ไม่ใช่ SCC · จะถูกถ้าชาย 34 ปี HIV CD4 80 มีผื่นนูนสีม่วงคล้ำหลายจุดที่องคชาตและขา biopsy พบ spindle cells",
  "E":"HTLV-1 สัมพันธ์กับ <b>adult T-cell leukemia/lymphoma</b> และ tropical spastic paraparesis · จะถูกถ้าชาย 55 ปีจากญี่ปุ่นตอนใต้ มีแคลเซียมสูง ต่อมน้ำเหลืองโต ผื่นผิวหนัง เลือดพบ flower cells"},
 trap="SCC ที่อวัยวะเพศชายอาจทำให้นึกถึงไวรัสกลุ่ม herpes หรือ HHV-8 ที่พบในผู้ติดเชื้อ HIV — ตัวแยกคือ <b>SCC ของเยื่อบุอวัยวะเพศ = HPV 16/18</b> แบบเดียวกับ CA cervix และ anal cancer · Kaposi เป็นรอยโรคหลอดเลือด ไม่ใช่ SCC",
 summary=["Penile SCC สัมพันธ์ <b>HPV ชนิดเสี่ยงสูง 16, 18</b> — กลไกแบบ CA cervix",
  "พบ HPV DNA ราว <b>50%</b> · <b>HPV16 มากสุด</b> (ราว 2/3 ของราย HPV+)",
  "E6 → ทำลาย <b>p53</b> · E7 → ยับยั้ง <b>Rb</b> · ใช้ p16 IHC เป็นตัวบ่งชี้",
  "WHO 2022: HPV-associated (basaloid, warty) vs HPV-independent (usual keratinizing, lichen sclerosus)",
  "ไวรัสอื่น: EBV → NPC · HBV → HCC · HHV-8 → Kaposi · HTLV-1 → ATLL",
  "สไลด์หน้า 82: HPV infection : type 16, 18 · ลายมือ \"~CA cervix\""],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงสไลด์หน้า 82 และ EAU-ASCO 2023 · สไลด์ไม่ได้บอกว่า HPV อธิบายได้เพียงราวครึ่งหนึ่ง อีกครึ่งเป็นชนิด HPV-independent ที่สัมพันธ์การอักเสบเรื้อรังและ lichen sclerosus (WHO 2022) จึงไม่ควรสรุปว่าทุกรายเกิดจาก HPV",
 mnemonic="<b>'16-18 = ปากมดลูก ทวารหนัก องคชาต'</b> — SCC อวัยวะเพศนึก HPV ก่อน",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); NCCN Guidelines: Penile Cancer 2025",
 variants=["ชาย 50 ปี biopsy penile SCC ชนิด basaloid → ย้อม p16 มักบวก บ่งชี้ HPV-associated",
  "ชาย 45 ปีมีหูดหงอนไก่ที่องคชาตเป็น ๆ หาย ๆ หลายปี → เสี่ยง penile SCC ควรตรวจติดตาม และคู่นอนควรคัดกรอง CA cervix",
  "ชาย 30 ปี HIV มีผื่นนูนแดงเรียบที่ glans biopsy เป็น penile intraepithelial neoplasia → สัมพันธ์ HPV รักษาเฉพาะที่"])
save(Q, OUT)

mk(Q, 169, [83],
 stem="A 66-year-old uncircumcised man has a painless, indurated ulcer on the glans penis for 3 months. It has not healed despite topical antibiotic and antifungal creams. Treponemal serology is negative, and he denies new sexual partners. Which diagnosis is most likely?",
 opts=["Primary syphilis with a solitary chancre","Recurrent genital herpes simplex infection","Chancroid from Haemophilus ducreyi","Lymphogranuloma venereum","Squamous cell carcinoma of the penis"],
 interp="ชาย 66 ปีไม่ได้ขลิบ มี<b>แผลแข็งไม่เจ็บที่ glans 3 เดือน</b> ยาทาไม่หาย serology ซิฟิลิสลบ ไม่มีคู่นอนใหม่ → ถามการวินิจฉัย หลักคือ<b>แผลเรื้อรังไม่เจ็บที่องคชาต = มะเร็งจนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b>",
 why="อาการนำของ penile SCC คือ<b>รอยโรคเรื้อรังที่ไม่เจ็บ</b> — แผ่นแข็ง (induration), แผล หรือก้อนกะหล่ำ ตำแหน่งที่พบบ่อยคือ <b>glans ราว 48% · prepuce ราว 21%</b> · ผู้ป่วยมักมาช้าเพราะไม่เจ็บ อาย หรือได้ยาทาซ้ำหลายรอบ · ตัวช่วยแยกจากแผลติดเชื้อ: (1) <b>เวลา</b> — แผลติดเชื้อทางเพศสัมพันธ์ส่วนใหญ่หายหรือเปลี่ยนลักษณะในไม่กี่สัปดาห์ (chancre หายเองใน 3–6 สัปดาห์) (2) <b>อาการเจ็บ</b> — herpes และ chancroid เจ็บมาก (3) อายุมาก ไม่ได้ขลิบ ไม่มีประวัติเสี่ยง · แผลที่ไม่หายเกิน 4–6 สัปดาห์หลังรักษาต้อง <b>biopsy</b> (punch หรือ excisional) ก่อนรักษาทุกครั้ง · สไลด์หน้า 83 <b>\"Chronic penile painless lesion\"</b> ลายมือ <b>\"ถ้าเจ็บ → infection, STD\"</b>",
 wrong={
  "A":"Chancre เป็นแผลเดี่ยว ขอบแข็ง ไม่เจ็บ คล้ายกัน แต่<b>หายเองใน 3–6 สัปดาห์</b> และ treponemal test มักบวก — โจทย์แผลอยู่ 3 เดือน serology ลบ · จะถูกถ้าชาย 24 ปีมีแผลเดี่ยวขอบแข็งไม่เจ็บที่ glans 10 วันหลังมีเพศสัมพันธ์ไม่ป้องกัน TPHA บวก",
  "B":"Herpes เป็นตุ่มน้ำกลุ่มแตกเป็นแผลตื้น <b>เจ็บแสบมาก</b> หายใน 7–10 วันแล้วกลับเป็นซ้ำ — โจทย์ไม่เจ็บและเป็นต่อเนื่อง · จะถูกถ้าชาย 30 ปีมีตุ่มน้ำกลุ่มเจ็บแสบที่ shaft เป็นซ้ำที่เดิมทุก 2–3 เดือน PCR พบ HSV-2",
  "C":"Chancroid เป็นแผล<b>เจ็บมาก</b> ขอบขรุขระเซาะใต้ พื้นมีหนอง ร่วมกับต่อมน้ำเหลืองขาหนีบโตเจ็บกลายเป็นฝี — โจทย์ไม่เจ็บ · จะถูกถ้าชาย 28 ปีมีแผลหลายแผลเจ็บมาก ขอบนุ่มเซาะใต้ หลังเที่ยวหญิงบริการ 5 วัน ร่วมกับ bubo ขาหนีบ",
  "D":"LGV (Chlamydia L1–L3) แผลเล็กไม่เจ็บหายเร็ว แล้วตามด้วย<b>ต่อมขาหนีบโตเจ็บ</b> (groove sign) — โจทย์แผลอยู่ 3 เดือน ไม่มีต่อมโต · จะถูกถ้าชาย 32 ปีมีแผลเล็กหายเอง 2 สัปดาห์ก่อน ตอนนี้ต่อมขาหนีบโตเจ็บเหนือและใต้ inguinal ligament"},
 trap="เห็นแผลที่องคชาตแล้วนึกถึงโรคติดต่อทางเพศสัมพันธ์ก่อน โดยเฉพาะ chancre ที่ไม่เจ็บเหมือนกัน — ตัวแยกคือ <b>เรื้อรังเกิน 4–6 สัปดาห์ + ไม่ตอบสนองต่อยา + serology ลบ + อายุมาก</b> = ต้องคิดถึงมะเร็งและ biopsy",
 summary=["แผล/ก้อน<b>เรื้อรังไม่เจ็บที่องคชาต</b> ไม่หายด้วยยา = <b>penile SCC</b> จนกว่าพิสูจน์ได้ว่าไม่ใช่",
  "ลักษณะ: induration · ulcer · cauliflower-like mass · ตำแหน่ง <b>glans ราว 48% · prepuce ราว 21%</b>",
  "Biopsy (punch/excisional) ทุกรายก่อนรักษา — แผลที่ไม่หายใน 4–6 สัปดาห์",
  "แผลเจ็บ: <b>herpes</b> (ตุ่มน้ำกลุ่ม) · <b>chancroid</b> (ขอบเซาะ + bubo)",
  "แผลไม่เจ็บ: <b>chancre</b> หายเองใน 3–6 สัปดาห์ · LGV แผลหายเร็วแล้วต่อมขาหนีบโต",
  "สไลด์หน้า 83: Chronic penile painless lesion · ลายมือ \"ถ้าเจ็บ → infection, STD\""],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงสไลด์หน้า 83 และ EAU-ASCO 2023 ที่ให้ยืนยันด้วยชิ้นเนื้อก่อนรักษา · ลายมือ 'ถ้าเจ็บ → infection, STD' ช่วยคัดกรองได้ แต่ไม่ใช่กฎตายตัว: มะเร็งที่ติดเชื้อซ้ำเจ็บได้ และ chancre ก็ไม่เจ็บ ต้องดูระยะเวลาและการตอบสนองต่อยาด้วย",
 mnemonic="<b>'แผลองคชาตไม่เจ็บ เกิน 6 สัปดาห์ ยาไม่หาย = ตัดชิ้นเนื้อ'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025; CDC Sexually Transmitted Infections Treatment Guidelines 2021",
 variants=["ชาย 70 ปีมีแผ่นแดงขอบชัดผิวกำมะหยี่ที่ glans 6 เดือน ไม่คัน ไม่เจ็บ → biopsy หา penile intraepithelial neoplasia (erythroplasia of Queyrat)",
  "ชาย 62 ปีก้อนกะหล่ำที่ glans biopsy ได้ SCC คลำต่อมขาหนีบไม่ได้ → ประเมิน dynamic sentinel node biopsy ตามระยะของรอยโรค",
  "ชาย 48 ปีแผลเดี่ยวไม่เจ็บที่ glans 2 สัปดาห์ เพิ่งมีคู่นอนใหม่ → ตรวจ treponemal test และ dark-field ก่อนคิดถึงมะเร็ง"])

mk(Q, 170, [83, 's24'],
 stem="A 70-year-old uncircumcised man has had a tight, non-retractable foreskin for years. For 2 months he has noticed a foul-smelling, purulent, blood-tinged preputial discharge despite two courses of oral antibiotics. A firm area is palpable through the foreskin over the glans. What is the most appropriate next step?",
 opts=["A further course of oral antibiotics","Topical corticosteroid cream for phimosis","Dorsal slit to expose and biopsy the glans","Urethral swab and empirical gonorrhea treatment","Staging CT of the abdomen and pelvis"],
 interp="ชาย 70 ปี <b>phimosis</b> มีหนองกลิ่นเหม็นปนเลือดเรื้อรัง 2 เดือน ยาปฏิชีวนะ 2 รอบไม่หาย คลำได้ส่วนแข็งใต้หนังหุ้ม แต่<b>มองไม่เห็นรอยโรค</b> → ถามขั้นต่อไป หลักคือ<b>มะเร็งซ่อนใต้หนังหุ้มต้องเปิดดูและตัดชิ้นเนื้อ</b>",
 why="ในผู้ป่วย <b>phimosis</b> มะเร็งที่ glans หรือหนังหุ้มด้านในถูกบังจนมองไม่เห็น อาการที่ออกมาจึงเป็นแค่<b>กลิ่นเหม็น หนอง เลือดออกจากใต้หนังหุ้ม</b> ซึ่งมักถูกรักษาเป็น balanoposthitis หรือหนองในซ้ำหลายรอบจนมะเร็งลุกลาม · ธงแดงในโจทย์: <b>เรื้อรังเกินหลายสัปดาห์ + ไม่ตอบสนองต่อยา + มีเลือดปน + คลำได้ส่วนแข็ง</b> → ต้อง<b>เปิดหนังหุ้มให้เห็น glans</b> ด้วย <b>dorsal slit</b> หรือ circumcision แล้ว <b>biopsy</b> รอยโรคเพื่อยืนยันชนิดและความลึกก่อนวางแผนผ่าตัด · CT/ภาพถ่ายระยะทำหลังได้ผลชิ้นเนื้อ · ชีทหน้า 24 <b>\"เป็นหนองมีกลิ่นเหม็นมาก อาจมองไม่เห็นก้อนที่อยู่ข้างใน อาจจะเข้าใจผิดว่าเป็นการอักเสบธรรมดา หรือเป็นหนองใน\"</b>",
 wrong={
  "A":"ยาปฏิชีวนะรักษา balanoposthitis จากแบคทีเรียได้ แต่ให้รอบที่สามโดยยังไม่เห็น glans ทำให้วินิจฉัยมะเร็งช้า · จะถูกถ้าชาย 50 ปีเบาหวาน หนังหุ้มเปิดได้ glans แดงไม่มีก้อนหรือแผล ได้ยา 5 วันดีขึ้นบางส่วน culture พบเชื้อดื้อยาตัวแรก",
  "B":"Topical steroid ใช้กับ phimosis ที่ไม่มีรอยโรคแฝง ช่วยให้หนังหุ้มนุ่มลงใน 4–8 สัปดาห์ — ไม่เหมาะเมื่อสงสัยมะเร็ง · จะถูกถ้าเด็กชาย 6 ปีหนังหุ้มเปิดไม่ได้ ปัสสาวะแล้วหนังหุ้มโป่ง ไม่มีการติดเชื้อ ผู้ปกครองต้องการเลี่ยงผ่าตัด",
  "D":"Urethral swab + รักษาหนองในใช้กับ<b>หนองจากรูท่อปัสสาวะ</b>เฉียบพลันหลังมีเพศสัมพันธ์ — โจทย์หนองมาจากใต้หนังหุ้ม เรื้อรัง ไม่มีประวัติเสี่ยง · จะถูกถ้าชาย 24 ปีมีหนองข้นไหลจากรูท่อปัสสาวะและแสบขัด 3 วันหลังมีเพศสัมพันธ์ไม่ป้องกัน",
  "E":"CT ช่องท้องและเชิงกรานใช้ประเมินต่อมน้ำเหลือง pelvic และการกระจาย<b>หลังยืนยันมะเร็งแล้ว</b> — ตอนนี้ยังไม่มีชิ้นเนื้อ · จะถูกถ้าชาย 65 ปี biopsy ยืนยัน penile SCC แล้ว คลำได้ต่อมน้ำเหลืองขาหนีบโตแข็ง FNA พบเซลล์มะเร็ง"},
 trap="เห็นหนองกลิ่นเหม็นแล้วคิดว่าเป็นการติดเชื้อ จึงให้ยาซ้ำหรือรักษาหนองใน — ตัวแยกคือ<b>มองไม่เห็นรอยโรคเพราะ phimosis + ยาไม่ได้ผล + เลือดปน + ส่วนแข็ง</b> = ต้องเปิดดูและ biopsy ก่อน ไม่ใช่ทำ CT ก่อนมีผลชิ้นเนื้อ",
 summary=["Phimosis + หนองกลิ่นเหม็น/เลือดเรื้อรังที่ยาไม่หาย = <b>สงสัยมะเร็งซ่อนใต้หนังหุ้ม → dorsal slit/circumcision + biopsy</b>",
  "มะเร็งที่ glans/หนังหุ้มด้านในถูก phimosis บัง จึง<b>มักถูกรักษาเป็นการอักเสบหรือหนองในซ้ำหลายรอบ</b>",
  "ธงแดง: เรื้อรังหลายสัปดาห์ · ยาไม่ได้ผล · มีเลือดปน · คลำได้ส่วนแข็ง · อายุมาก",
  "ลำดับ: เปิดดู → biopsy → ค่อยประเมินต่อมขาหนีบและภาพถ่ายระยะ",
  "ต่อมขาหนีบโตในมะเร็งองคชาต: ปัจจุบันทำ <b>FNA/biopsy</b> ไม่ใช่ให้ยาฆ่าเชื้อรอดู",
  "สไลด์หน้า 83: Phimosis : obscure lesion – Foul prepuital odor – Discharge / bleeding"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงสไลด์หน้า 83 ชีทหน้า 24 และ EAU-ASCO 2023 ที่ให้ยืนยันด้วยชิ้นเนื้อก่อนรักษา · ชีทหน้า 24 ใช้ staging A–D แบบเก่า ปัจจุบันใช้ TNM 8th และต่อมขาหนีบที่คลำได้ให้ทำ FNA แทนการให้ยาฆ่าเชื้อรอดูตามแนวเดิม",
 mnemonic="<b>'หนังเปิดไม่ได้ หนองเหม็นไม่หาย = ผ่าหนังดู แล้วตัดชิ้นเนื้อ'</b>",
 guide="EAU-ASCO Collaborative Guidelines on Penile Cancer 2023; NCCN Guidelines: Penile Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the penis",
 variants=["ชาย 65 ปีขลิบเพื่อรักษา phimosis → ส่งหนังหุ้มที่ตัดออกตรวจพยาธิทุกราย เพราะอาจพบมะเร็งหรือ PeIN ที่มองไม่เห็นก่อนผ่าตัด",
  "ชาย 72 ปี phimosis มีเลือดซึมจากใต้หนังหุ้ม ultrasound พบก้อนที่ glans → ยังต้องเปิดดูและ biopsy ภาพถ่ายยืนยันชนิดไม่ได้",
  "ชาย 60 ปี penile SCC รอยโรคเล็กที่ glans ไม่ลึก → glans-preserving surgery หรือ partial glansectomy แทนตัดองคชาต"])
save(Q, OUT)

# ---- แก้หลังตรวจอิสระ (ผู้ตรวจ 161–170) ----
def _R(k,f,old,new):
    v=Q[k][f]
    if isinstance(v,list):
        assert any(old in x for x in v),(k,f,old); Q[k][f]=[x.replace(old,new) for x in v]
    elif isinstance(v,dict):
        assert any(old in x for x in v.values()),(k,f,old); Q[k][f]={a:x.replace(old,new) for a,x in v.items()}
    else:
        assert old in v,(k,f,old); Q[k][f]=v.replace(old,new)
# 161: EAU 2025 relapse stage I seminoma (surveillance) 12–20%
_R('161','why',"ราว <b>15–20%</b>","ราว <b>12–20%</b>")
_R('161','summary',"ราว 15–20%","ราว 12–20%")
# 162: EP×4 เป็นทางเลือกมาตรฐานของ good risk ไม่ใช่เฉพาะรายห้าม bleomycin
_R('162','wrong',"EP 4 รอบใช้กับ <b>metastatic GCT กลุ่มพยากรณ์ดี</b> ที่ห้ามใช้ bleomycin","EP 4 รอบเป็นทางเลือกแทน BEP 3 รอบใน <b>metastatic GCT กลุ่มพยากรณ์ดี</b> มักเลือกเมื่อห้าม bleomycin")
# 163: สัดส่วนเนื้อในก้อนค้างตาม EAU 2025 (มะเร็ง 6–10% · teratoma 33–50% · necrosis ~40%)
_R('163','why',"เนื้อตาย/พังผืดราว 40–50% · <b>teratoma ราว 35–40%</b> · มะเร็งที่ยังมีชีวิตราว 10%","เนื้อตาย/พังผืดราว 40% · <b>teratoma ราว 35–50%</b> · มะเร็งที่ยังมีชีวิตราว 6–10%")
_R('163','summary',"เนื้อตาย ~40–50% · <b>teratoma ~35–40%</b> · มะเร็งมีชีวิต ~10%","เนื้อตาย ~40% · <b>teratoma ~35–50%</b> · มะเร็งมีชีวิต ~6–10% (EAU 2025)")
# 164: ตัวเลข >90% เป็นของ primary nerve-sparing RPLND (หลังเคมีต่ำกว่า)
_R('164','why',"ซึ่งคงการหลั่งได้มากกว่า 90% ในมือผู้ชำนาญ","ซึ่งใน primary RPLND คงการหลั่งได้ &gt;90% (หลังเคมีราว 75–80%)")
# 166: VIP ใช้แทน BEP 4 รอบในกลุ่ม intermediate/poor · good risk ใช้ EP 4 รอบ
_R('166','why',"ถ้าห้าม bleomycin ใช้ EP 4 รอบ หรือ VIP","ถ้าห้าม bleomycin: good risk ใช้ EP 4 รอบ · intermediate/poor ใช้ VIP 4 รอบ")
_R('166','variants',"ชาย 38 ปี metastatic NSGCT DLCO ต่ำจากโรคปอดเรื้อรัง → VIP 4 รอบแทน BEP เพื่อเลี่ยงพิษปอดจาก bleomycin",
   "ชาย 38 ปี NSGCT intermediate risk AFP 3,000 ng/mL DLCO ต่ำจากโรคปอดเรื้อรัง → VIP 4 รอบแทน BEP 4 รอบ เลี่ยงพิษปอดจาก bleomycin")
# 169: chancre ขึ้นราว 3 สัปดาห์ (10–90 วัน) serology อาจยังลบช่วงแรก · variant 3 ซ้ำเคส "จะถูกถ้า" ข้อ A
_R('169','wrong',"ที่ glans 10 วันหลังมีเพศสัมพันธ์ไม่ป้องกัน TPHA บวก","ที่ glans 3 สัปดาห์หลังมีเพศสัมพันธ์ไม่ป้องกัน TPHA บวก")
_R('169','variants',"ชาย 48 ปีแผลเดี่ยวไม่เจ็บที่ glans 2 สัปดาห์ เพิ่งมีคู่นอนใหม่ → ตรวจ treponemal test และ dark-field ก่อนคิดถึงมะเร็ง",
   "ชาย 68 ปีแผลแข็งที่ glans biopsy ตื้นครั้งแรกเป็นแค่การอักเสบ แต่แผลยังโตต่อ → biopsy ซ้ำให้ลึกพอ ผลลบครั้งแรกไม่ตัดมะเร็ง")
save(Q, OUT)
# ตัดความยาวหลังแก้ (lenchk)
_R('162','wrong'," AFP 400 ng/mL hCG ปกติ LDH ปกติ (good risk ห้าม bleomycin)"," AFP 400 ng/mL hCG และ LDH ปกติ")
_R('162','wrong',"EP 4 รอบเป็นทางเลือกแทน BEP 3 รอบใน","EP 4 รอบเป็นทางเลือกแทน BEP 3 รอบของ")
_R('169','wrong',"ขอบแข็ง ไม่เจ็บ คล้ายกัน แต่","ขอบแข็ง ไม่เจ็บ แต่")
save(Q, OUT)
