import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r14.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 131, [67, 's12'],
 stem="A 60-year-old man needing radical cystectomy, with normal renal function and urethra, refuses a urine bag. Which option suits him?",
 opts=["Orthotopic ileal neobladder, voiding by abdominal straining",
       "Ileal conduit, draining continuously into a stoma appliance",
       "Cutaneous ureterostomy, draining directly into a skin pouch",
       "Orthotopic ileal neobladder, voiding by detrusor reflex contraction",
       "Ureterosigmoidostomy, voiding urine mixed with stool per rectum"],
 interp="ชาย 60 ปีต้องตัดกระเพาะปัสสาวะ ไตและ urethra ปกติ ไม่ยอมติดถุงหน้าท้อง → ถาม diversion ที่เหมาะและกลไกการถ่าย หลักคือ <b>orthotopic neobladder</b> ต่อ urethra ถ่ายโดยเบ่งท้องเพราะลำไส้ไม่มี detrusor",
 why="หลัง radical cystectomy ทางออกปัสสาวะแบ่งเป็น <b>incontinent</b> (ileal conduit, cutaneous ureterostomy — ติดถุงตลอด) และ <b>continent</b> (orthotopic neobladder, continent cutaneous pouch) · ผู้ที่ไม่อยากมีถุง ไต/ตับดี ขอบ urethra ไม่มีมะเร็ง และสวนเองได้ถ้าจำเป็น เหมาะกับ <b>orthotopic neobladder</b>: ใช้ ileum ราว 50–60 cm ผ่าเปิดตามยาว (detubularize) ทำลายการบีบเป็นจังหวะ เย็บเป็นถุงทรงกลม<b>ความดันต่ำ ความจุมาก</b> ต่อ ureter และต่อเข้ากับ urethra ที่ยังมี external sphincter จึงกลั้นได้ · เวลาถ่ายต้อง<b>คลาย pelvic floor แล้วเบ่งเพิ่มความดันในช่องท้อง</b> เพราะถุงลำไส้<b>ไม่มี detrusor</b> และไม่มี micturition reflex ต้องถ่ายตามเวลาทุก 2–3 ชม. · กลางวันกลั้นได้ราว 85–100% กลางคืนต่ำกว่า · บางรายถ่ายไม่หมดต้อง<b>สวนเอง (CIC)</b> พบบ่อยกว่าในผู้หญิง · สไลด์หน้า 67 ลายมือเหนือ NEOBLADDER <b>\"ฉี่โดยใช้ abdominal P\"</b>",
 wrong={
  "B":"Ileal conduit เป็น <b>incontinent diversion</b> ปัสสาวะไหลออกทาง stoma ตลอดต้องติดถุง ผ่าตัดง่าย electrolyte ผิดปกติน้อย แต่ขัดความต้องการของผู้ป่วยในโจทย์ที่ทำ neobladder ได้ · จะถูกถ้าชาย 80 ปีโรคร่วมมาก มือสั่นสวนเองไม่ได้ และยอมรับการติดถุง",
  "C":"Cutaneous ureterostomy เปิด ureter ที่ผิวหนังโดยตรง ไม่ใช้ลำไส้ ผ่าตัดสั้นสุด แต่ยังติดถุงและ stoma ตีบบ่อย · จะถูกถ้าชาย 85 ปี ASA 4 ต้องทำ salvage cystectomy จากเลือดออกไม่หยุด และลำไส้เป็นพังผืดจากการฉายแสงจนใช้ทำ diversion ไม่ได้",
  "D":"เลือกถุงถูกแต่กลไกผิด — ลำไส้ที่ detubularize ไม่มี detrusor และไม่มี micturition reflex จึงบีบไล่ปัสสาวะเองไม่ได้ ต้องคลาย pelvic floor แล้วเบ่งท้อง · ไม่มีสถานการณ์ใดที่ neobladder จากลำไส้ถ่ายด้วย detrusor reflex เพราะ detrusor ถูกตัดออกไปพร้อมกระเพาะปัสสาวะแล้ว",
  "E":"Ureterosigmoidostomy ต่อ ureter เข้า sigmoid ปัสสาวะออกปนอุจจาระ ไม่ต้องติดถุง แต่เสี่ยง hyperchloremic acidosis, pyelonephritis และมะเร็งลำไส้ที่รอยต่อ จึงแทบเลิกใช้ · จะถูกถ้าเด็กชาย bladder exstrophy ในพื้นที่ที่หาถุง stoma ไม่ได้ ไตปกติ และหูรูดทวารหนักแข็งแรง"},
 trap="เห็นคำว่า 'bladder ใหม่' แล้วคิดว่าจะบีบตัวถ่ายได้เหมือนเดิม — neobladder คือลำไส้ <b>ไม่มี detrusor</b> · จำคู่กัน: ไม่อยากมีถุง + urethra/ไตดี = neobladder และถ่ายด้วย <b>abdominal pressure</b> ไม่ใช่ reflex",
 summary=["<b>ไม่อยากมีถุง + ขอบ urethra ไม่มีมะเร็ง + ไต/ตับดี → orthotopic neobladder</b> ต่อเข้า urethra",
  "ถ่ายโดย <b>คลาย pelvic floor + เบ่งเพิ่มความดันในช่องท้อง</b> — ลำไส้ไม่มี detrusor ไม่รู้สึกปวดถ่ายแบบเดิม ต้องถ่ายตามเวลา",
  "ใช้ ileum ราว 50–60 cm · detubularize ทำลายการบีบเป็นจังหวะ → ถุงความดันต่ำ ความจุมาก (สุดท้ายราว 400–500 mL)",
  "กลั้น: กลางวันราว 85–100% · กลางคืนต่ำกว่า (60–95%) → ตั้งปลุกถ่ายกลางคืน",
  "ถ่ายไม่หมด → CIC พบบ่อยกว่าในผู้หญิง · ต้องมีมือ/สติปัญญาพอสวนเองได้ก่อนเลือก neobladder",
  "Incontinent = ileal conduit, cutaneous ureterostomy (ติดถุง) · continent = neobladder, continent cutaneous pouch (สวนทางรูหน้าท้อง)",
  "ชีทหน้า 12: neobladder 'ถ่ายปัสสาวะได้โดยการเบ่งกล้ามเนื้อท้อง หรือต้องสวนปัสสาวะตัวเอง'"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ลายมือสไลด์หน้า 67 'ฉี่โดยใช้ abdominal P' และชีทหน้า 12 'ถ่ายปัสสาวะได้โดยการเบ่งกล้ามเนื้อท้อง' ตรงกับ EAU MIBC 2025 · จุดต่าง: ชีทว่า neobladder 'คุณภาพชีวิตดีกว่า' ileal conduit แต่ EAU 2025 ยังไม่พบว่าแบบใดเหนือกว่าชัดเจน การเลือกขึ้นกับผู้ป่วยหลังได้ข้อมูลครบ",
 mnemonic="<b>'Neo = No bag + No detrusor → เบ่งท้อง'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Urinary diversion; AUA/ASCO/SUO Guideline on Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer 2024; Campbell-Walsh-Wein Urology 13th ed. (2025) — Orthotopic urinary diversion",
 variants=["ชาย 62 ปีหลังทำ neobladder ปัสสาวะราดเฉพาะกลางคืน → ตั้งนาฬิกาปลุกถ่ายกลางคืน เพราะ sphincter คลายขณะหลับและไม่รู้สึกปวดถ่าย",
  "ชาย 65 ปีหลังทำ neobladder หายใจหอบลึก Cl สูง HCO3 ต่ำ → hyperchloremic metabolic acidosis จากลำไส้ดูดกลับ ให้ sodium bicarbonate",
  "ชาย 60 ปีอยากทำ neobladder แต่ข้อนิ้วผิดรูปจาก RA สวนเองไม่ได้ → ileal conduit เพราะ neobladder อาจต้องสวนเอง",
  "หญิง 58 ปีหลังทำ neobladder ปัสสาวะค้างมากและติดเชื้อซ้ำ → สอนสวนปัสสาวะเองเป็นระยะ (CIC)"])

mk(Q, 132, [67],
 stem="A 72-year-old man undergoes radical cystectomy for muscle-invasive bladder cancer. The surgeon isolates a bowel segment, anastomoses both ureters to its proximal end, and brings its distal end out as a right lower quadrant stoma that drains continuously into an appliance. Which statement about this diversion is most accurate?",
 opts=["It uses short terminal ileum with few metabolic effects",
       "It uses about 60 cm of ileum anastomosed to the native urethra",
       "It commonly causes hypochloremic hypokalemic metabolic alkalosis",
       "It requires intermittent self-catheterization through the stoma",
       "It typically causes hyponatremic hyperkalemic metabolic acidosis"],
 interp="ตัดลำไส้ส่วนสั้น ต่อ ureter ทั้งสองข้างที่ปลายต้น เปิดปลายอีกด้านเป็น stoma ท้องน้อยขวา ปัสสาวะไหลลงถุงตลอด = <b>ileal conduit</b> → ถามลักษณะของ diversion นี้: ใช้ลำไส้ส่วนใด ยาวแค่ไหน และผลต่อ electrolyte",
 why="<b>Ileal conduit</b> เป็น <b>incontinent diversion</b> ที่ทำบ่อยและง่ายที่สุด: แยก <b>terminal ileum ยาวราว 15–20 cm</b> โดยเว้น ileum ส่วนปลายราว 15–20 cm ก่อน ileocecal valve (คงการดูดซึม B12 และ bile salt) ต่อ ureter ทั้งสองข้างที่ปลายต้น ปลายอีกด้านทำ stoma ท้องน้อยขวา ปัสสาวะ<b>ไหลผ่าน ไม่ได้เก็บกัก</b> · ลำไส้สั้นและสัมผัสปัสสาวะไม่นาน การดูดกลับ NH4+ และ Cl− จึงน้อย → <b>electrolyte ผิดปกติน้อยกว่า</b> continent diversion ที่ใช้ลำไส้ยาวและเก็บปัสสาวะนาน (ileum/colon ถ้าเกิดปัญหาเป็น hyperchloremic metabolic acidosis) · จึงเหมาะกับผู้สูงอายุ โรคร่วมมาก ไตเสื่อม หรือ urethra มีมะเร็ง · ภาวะแทรกซ้อน: stoma ตีบ, parastomal hernia, ureteroileal stricture, pyelonephritis, นิ่ว · สไลด์หน้า 67 ลายมือ <b>\"terminal ileum ต่อ ureter\"</b> และ <b>\"ทำให้เกิด electrolyte imbalance น้อย\"</b>",
 wrong={
  "B":"ileum ราว 60 cm ต่อเข้า urethra คือ <b>orthotopic neobladder</b> (continent) — โจทย์เปิดปลายลำไส้เป็น stoma ไหลลงถุงตลอด จึงเป็น conduit ที่ใช้ลำไส้สั้นกว่ามาก · จะถูกถ้าชาย 58 ปีไตปกติ ขอบ urethra ไม่มีมะเร็ง ศัลยแพทย์สร้างถุงจากลำไส้แล้วต่อเข้ากับ urethra",
  "C":"Hypochloremic hypokalemic metabolic alkalosis เกิดจาก<b>กระเพาะอาหาร</b>ที่หลั่ง HCl ทิ้งไปกับปัสสาวะ — ileum ถ้าก่อปัญหาเป็น hyperchloremic acidosis และใน conduit พบน้อย · จะถูกถ้าเด็ก 10 ปีที่ทำ bladder augmentation ด้วยกระเพาะอาหาร แล้วอาเจียน Cl ต่ำ HCO3 สูง",
  "D":"สวนผ่าน stoma เป็นระยะคือ <b>continent cutaneous pouch</b> ที่มีกลไกกันรั่ว เช่น ileocecal valve หรือ appendix — conduit ไม่มีที่เก็บ ปัสสาวะไหลออกเองจึงไม่ต้องสวน · จะถูกถ้าชาย 50 ปี urethra มีมะเร็งแต่ไม่อยากติดถุง ศัลยแพทย์สร้างถุงจาก right colon และทำรูเล็กที่สะดือไว้สวน",
  "E":"Hyponatremic hyperkalemic metabolic acidosis เป็นลักษณะของ <b>jejunum</b> ที่ปล่อย Na และ Cl ออกและดูด K กลับ — ileum ไม่ทำให้เกิด jejunal conduit จึงแทบไม่ใช้ · จะถูกถ้าชาย 70 ปีที่ ileum และ colon เสียหายจากรังสี ต้องใช้ jejunal conduit แล้วซึม Na ต่ำ K สูง"},
 trap="สับสนระหว่าง 'ileum ต่อ urethra' กับ 'ileum ทำ stoma' — ดูว่าปลายลำไส้ไปไหน: เปิดที่ผิวหนังและไหลตลอด = conduit (สั้นราว 15–20 cm) · ต่อ urethra = neobladder (ราว 60 cm) · ส่วน alkalosis = stomach · Na ต่ำ K สูง = jejunum",
 summary=["<b>Ileal conduit = incontinent · terminal ileum สั้นราว 15–20 cm · stoma ท้องน้อยขวา · ติดถุงตลอด</b>",
  "เว้น ileum ปลายราว 15–20 cm ก่อน ileocecal valve → คงการดูดซึม B12 และ bile salt",
  "ลำไส้สั้น + ปัสสาวะผ่านเร็ว → <b>electrolyte ผิดปกติน้อย</b> = ข้อดีหลักเทียบ continent diversion",
  "Electrolyte ตามส่วนลำไส้: stomach = hypochloremic metabolic alkalosis · jejunum = Na ต่ำ K สูง acidosis · ileum/colon = hyperchloremic metabolic acidosis",
  "ภาวะแทรกซ้อน: stoma ตีบ · parastomal hernia · ureteroileal stricture · pyelonephritis · นิ่ว · ไตเสื่อมระยะยาว",
  "เลือก conduit เมื่อ: สูงอายุ โรคร่วมมาก ไต/ตับเสื่อม urethra มีมะเร็ง หรือสวนเองไม่ได้",
  "สไลด์หน้า 67: INCONTINENCE : CONDUIT · ลายมือ 'terminal ileum ต่อ ureter' · '~15 cm'"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ลายมือสไลด์หน้า 67 'terminal ileum ต่อ ureter' และ 'ทำให้เกิด electrolyte imbalance น้อย' ตรงกับ Campbell-Walsh-Wein 13e · ลายมือ '~15 cm' ข้าง stoma อ่านได้ทั้งความยาว conduit หรือระยะที่เว้นจาก ileocecal valve (ตำราให้ราว 15–20 cm ทั้งคู่) จึงไม่ใช้ตัดสินคำตอบ",
 mnemonic="<b>'Conduit = Conduct ไม่ Collect — ท่อสั้น ไหลผ่าน ดูดกลับน้อย'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Use of intestinal segments in urinary diversion; EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Urinary diversion",
 variants=["ชาย 70 ปีหลังทำ ileal conduit 3 ปี ก้อนโป่งรอบ stoma เวลาไอ ถุงรั่วบ่อย → parastomal hernia พิจารณาซ่อมด้วย mesh",
  "ชาย 66 ปีหลังทำ conduit 1 ปี hydronephrosis ซ้ายใหม่ creatinine ขึ้น → ureteroileal stricture ใส่ nephrostomy แล้วแก้รอยต่อ",
  "หญิง 68 ปี ileum เสียหายจากฉายแสงอุ้งเชิงกราน → ใช้ transverse colon conduit ที่อยู่นอกลำแสง",
  "ชาย 74 ปีหลังทำ conduit stoma หดเล็ก ไตบวมสองข้าง → stomal stenosis ต้องแก้ไข stoma"])

mk(Q, 133, [67, 's12'],
 stem="A 66-year-old man needing cystectomy has prostatic urethral carcinoma and serum creatinine 2.4 mg/dL. Which urinary diversion is most appropriate?",
 opts=["Orthotopic ileal neobladder","Continent cutaneous ileocolic pouch","Ileal conduit","Ureterosigmoidostomy","Augmentation ileocystoplasty"],
 interp="ต้องตัดกระเพาะปัสสาวะ มะเร็งลาม prostatic urethra และ creatinine 2.4 mg/dL → ถาม diversion ที่เหมาะ: urethra มีมะเร็ง = ห้าม neobladder · ไตเสื่อม = ห้าม continent ทุกแบบ → เหลือ <b>ileal conduit</b>",
 why="เลือก diversion ดูสองแกน: <b>(1) urethra</b> — มะเร็งที่ prostatic urethra (โดยเฉพาะลามถึง stroma) หรือ frozen section ขอบ urethra บวก ต้องทำ <b>urethrectomy</b> จึง<b>ห้าม orthotopic neobladder</b> · <b>(2) ไตและตับ</b> — continent diversion ทุกแบบ (neobladder, continent cutaneous pouch, ureterosigmoidostomy) ใช้ลำไส้ยาวและเก็บปัสสาวะนาน ดูดซึม NH4+ และ Cl− กลับ ไตที่เสื่อมขับกรดไม่ทัน → <b>metabolic acidosis รุนแรง</b> และไตแย่ลง (ตำรามักใช้ creatinine ราว &gt;2 mg/dL หรือ eGFR ราว &lt;35–40 mL/min เป็นข้อห้าม) ตับเสื่อมกำจัด ammonia ไม่ได้ · <b>Ileal conduit</b> ใช้ลำไส้สั้น ปัสสาวะผ่านเร็ว ดูดกลับน้อย และไม่พึ่ง urethra จึง<b>ปลอดภัยที่สุด</b>ในผู้ป่วยในโจทย์ · สไลด์หน้า 67 INCONTINENCE : CONDUIT ลายมือ <b>\"ทำให้เกิด electrolyte imbalance น้อย\"</b>",
 wrong={
  "A":"Neobladder ต้องต่อเข้ากับ urethra ที่<b>ปลอดมะเร็ง</b> และต้องอาศัยไตที่ดีพอขับกรดจากลำไส้ยาวราว 50–60 cm — ผู้ป่วยในโจทย์ขาดทั้งสองข้อ · จะถูกถ้าชาย 60 ปี creatinine 0.9 mg/dL frozen section ขอบ urethra ลบ สวนเองได้ และไม่อยากติดถุง",
  "B":"Continent cutaneous pouch ไม่พึ่ง urethra จึงใช้ได้แม้ urethra มีมะเร็ง แต่ใช้ลำไส้ยาวและเก็บปัสสาวะนาน ห้ามในไตเสื่อม · จะถูกถ้าชาย 55 ปีมะเร็งลาม prostatic urethra ต้องตัด urethra แต่ creatinine 0.8 mg/dL มือคล่อง และไม่อยากติดถุง",
  "D":"Ureterosigmoidostomy ให้ปัสสาวะปนอุจจาระใน sigmoid ดูดกลับมาก → hyperchloremic acidosis รุนแรง ห้ามในไตเสื่อม และเสี่ยงมะเร็งลำไส้ที่รอยต่อ · จะถูกถ้าชาย 20 ปี bladder exstrophy ซ่อมล้มเหลวหลายครั้ง ไตปกติ หูรูดทวารหนักดี และไม่ยอมติดถุง",
  "E":"Augmentation ileocystoplasty เย็บลำไส้<b>เสริม</b>กระเพาะปัสสาวะเดิม ไม่ได้ตัดกระเพาะปัสสาวะออก จึงใช้กับมะเร็งไม่ได้ และดูดกลับมากในไตเสื่อม · จะถูกถ้าเด็ก 12 ปี neurogenic bladder จาก myelomeningocele ความจุน้อย ความดันสูง ไตปกติ และยาไม่ได้ผล"},
 trap="เห็นว่า urethra มีมะเร็งแล้วข้ามไป continent cutaneous pouch เพราะ 'ไม่ต้องติดถุง' — ลืมว่า creatinine 2.4 ห้าม continent diversion ทุกแบบ · มองสองแกนเสมอ: urethra ตัดสิน neobladder · ไต/ตับตัดสินว่าทำ continent ได้หรือไม่",
 summary=["<b>Urethra มีมะเร็ง + ไตเสื่อม → ileal conduit</b>",
  "Urethra มีมะเร็ง (prostatic urethra stroma, frozen section ขอบบวก) → urethrectomy → <b>ห้าม neobladder</b>",
  "ไต/ตับเสื่อม → <b>ห้าม continent diversion ทุกแบบ</b> (ดูดกลับ NH4+ Cl− → acidosis, ammonia) · เกณฑ์ที่ใช้บ่อย creatinine ราว &gt;2 mg/dL หรือ eGFR ราว &lt;35–40",
  "ข้อห้าม neobladder อื่น: สวนเองไม่ได้ · หูรูดเสีย · urethral stricture ซับซ้อน · ฉายแสงอุ้งเชิงกรานมาก · life expectancy สั้น",
  "Conduit: ลำไส้สั้น ปัสสาวะผ่านเร็ว electrolyte ผิดปกติน้อย ไม่พึ่ง urethra",
  "ชีทหน้า 12 มี 3 ทาง: ileal loop (ถุงหน้าท้อง) · neobladder (ต่อ urethra) · continent diversion (สวนทางรูหน้าท้อง)"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — EAU MIBC 2025 ระบุมะเร็งที่ขอบ urethra และไต/ตับเสื่อมเป็นข้อห้ามของ continent diversion สอดคล้องกับข้อดี 'electrolyte imbalance น้อย' บนสไลด์หน้า 67 · ชีทหน้า 12 ว่า neobladder 'คุณภาพชีวิตดีกว่า' โดยไม่ระบุข้อห้ามเหล่านี้ และ EAU ยังไม่พบว่าแบบใดเหนือกว่าชัดเจน · เกณฑ์ไตแต่ละตำราต่างกันเล็กน้อย",
 mnemonic="<b>'Urethra เสีย ห้าม Neo · ไตเสีย ห้าม Continent → เหลือ Conduit'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Urinary diversion; Campbell-Walsh-Wein Urology 13th ed. (2025) — Cutaneous continent and orthotopic urinary diversion",
 variants=["หญิง 64 ปีมะเร็งลาม bladder neck และ urethra ไตปกติ ไม่อยากติดถุง → continent cutaneous pouch ร่วม urethrectomy",
  "ชาย 70 ปี cirrhosis Child B ต้องทำ cystectomy → ileal conduit เพราะตับกำจัด ammonia ที่ดูดกลับไม่ได้ เสี่ยง encephalopathy",
  "ชาย 62 ปีวางแผน neobladder แต่ frozen section ขอบ urethra พบมะเร็งระหว่างผ่าตัด → urethrectomy ร่วม diversion ที่ไม่ใช่ orthotopic",
  "ชาย 68 ปี creatinine 2.5 จากก้อนอุด ureter สองข้าง หลังใส่ nephrostomy ลดเหลือ 1.0 → ประเมินใหม่ว่าทำ continent diversion ได้"])

# --- ตัดความยาวข้อ 131–133 ให้ไม่เกินเพดาน (lenchk) ---
def upd(n, wrong=None, **kw):
    q = Q[str(n)]; q.update(kw)
    if wrong: q['wrong'].update(wrong)

upd(131,
 why="หลัง radical cystectomy ทางออกปัสสาวะแบ่งเป็น <b>incontinent</b> (ileal conduit, cutaneous ureterostomy — ติดถุงตลอด) และ <b>continent</b> (orthotopic neobladder, continent cutaneous pouch) · ผู้ที่ไม่อยากมีถุง ไต/ตับดี ขอบ urethra ไม่มีมะเร็ง และสวนเองได้ถ้าจำเป็น เหมาะกับ <b>orthotopic neobladder</b>: ใช้ ileum ราว 50–60 cm ผ่าเปิดตามยาว (detubularize) ทำลายการบีบเป็นจังหวะ เย็บเป็นถุงทรงกลม<b>ความดันต่ำ ความจุมาก</b> ต่อ ureter และต่อเข้ากับ urethra ที่ยังมี external sphincter จึงกลั้นได้ · เวลาถ่ายต้อง<b>คลาย pelvic floor แล้วเบ่งเพิ่มความดันในช่องท้อง</b> เพราะถุงลำไส้<b>ไม่มี detrusor</b> และไม่มี micturition reflex ต้องถ่ายตามเวลา · กลางวันกลั้นได้ราว 85–100% กลางคืนต่ำกว่า · บางรายถ่ายไม่หมดต้อง<b>สวนเอง (CIC)</b> · สไลด์หน้า 67 ลายมือเหนือ NEOBLADDER <b>\"ฉี่โดยใช้ abdominal P\"</b>",
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ลายมือสไลด์หน้า 67 'ฉี่โดยใช้ abdominal P' และชีทหน้า 12 'ถ่ายปัสสาวะได้โดยการเบ่งกล้ามเนื้อท้อง' ตรงกับ EAU MIBC 2025 · จุดต่าง: ชีทว่า neobladder 'คุณภาพชีวิตดีกว่า' แต่ EAU 2025 ยังไม่พบว่าแบบใดเหนือกว่าชัดเจน",
 variants=["ชาย 62 ปีหลังทำ neobladder ปัสสาวะราดเฉพาะกลางคืน → ตั้งนาฬิกาปลุกถ่ายกลางคืน",
  "ชาย 65 ปีหลังทำ neobladder หายใจหอบลึก Cl สูง HCO3 ต่ำ → hyperchloremic metabolic acidosis ให้ sodium bicarbonate",
  "ชาย 60 ปีข้อนิ้วผิดรูปจาก RA สวนเองไม่ได้ → เลือก ileal conduit แทน neobladder",
  "หญิง 58 ปีหลังทำ neobladder ปัสสาวะค้างมากและติดเชื้อซ้ำ → สอนสวนปัสสาวะเองเป็นระยะ (CIC)"],
 wrong={
  "B":"Ileal conduit เป็น <b>incontinent diversion</b> ไหลออกทาง stoma ตลอด ต้องติดถุง ผ่าตัดง่าย electrolyte ผิดปกติน้อย แต่ขัดความต้องการของผู้ป่วยในโจทย์ · จะถูกถ้าชาย 80 ปีโรคร่วมมาก มือสั่นสวนเองไม่ได้ และยอมรับการติดถุง",
  "C":"Cutaneous ureterostomy เปิด ureter ที่ผิวหนังโดยตรง ไม่ใช้ลำไส้ ผ่าตัดสั้นสุด แต่ติดถุงและ stoma ตีบบ่อย · จะถูกถ้าชาย 85 ปี ASA 4 ต้องตัดกระเพาะปัสสาวะเพราะเลือดออกไม่หยุด และลำไส้เป็นพังผืดจากรังสีจนใช้ไม่ได้",
  "D":"เลือกถุงถูกแต่กลไกผิด — ลำไส้ไม่มี detrusor และไม่มี micturition reflex จึงบีบไล่ปัสสาวะเองไม่ได้ ต้องคลาย pelvic floor แล้วเบ่งท้อง · ไม่มีสถานการณ์ใดที่ neobladder จากลำไส้ถ่ายด้วย detrusor reflex เพราะ detrusor ถูกตัดออกไปแล้ว",
  "E":"Ureterosigmoidostomy ต่อ ureter เข้า sigmoid ปัสสาวะออกปนอุจจาระ ไม่ต้องติดถุง แต่เสี่ยง acidosis, pyelonephritis และมะเร็งลำไส้ที่รอยต่อ จึงแทบเลิกใช้ · จะถูกถ้าเด็ก bladder exstrophy ในพื้นที่ที่หาถุง stoma ไม่ได้ ไตปกติ หูรูดทวารหนักดี"})

upd(132,
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ลายมือสไลด์หน้า 67 'terminal ileum ต่อ ureter' และ 'ทำให้เกิด electrolyte imbalance น้อย' ตรงกับ Campbell-Walsh-Wein 13e · ลายมือ '~15 cm' อ่านได้ทั้งความยาว conduit หรือระยะเว้นจาก ileocecal valve จึงไม่ใช้ตัดสินคำตอบ",
 wrong={
  "B":"ileum ราว 60 cm ต่อ urethra คือ <b>orthotopic neobladder</b> — โจทย์เปิดปลายลำไส้เป็น stoma ไหลลงถุงตลอด จึงเป็น conduit ที่สั้นกว่ามาก · จะถูกถ้าชาย 58 ปีไตปกติ ขอบ urethra ไม่มีมะเร็ง ศัลยแพทย์สร้างถุงจากลำไส้แล้วต่อเข้ากับ urethra",
  "C":"Hypochloremic hypokalemic alkalosis เกิดจาก<b>กระเพาะอาหาร</b>ที่หลั่ง HCl ทิ้งไปกับปัสสาวะ — ileum ถ้าก่อปัญหาเป็น hyperchloremic acidosis และพบน้อยใน conduit · จะถูกถ้าเด็ก 10 ปีที่ทำ augmentation ด้วยกระเพาะอาหาร แล้วอาเจียน Cl ต่ำ HCO3 สูง",
  "D":"สวนผ่าน stoma เป็นระยะคือ <b>continent cutaneous pouch</b> ที่มีกลไกกันรั่ว — conduit ไม่มีที่เก็บ ปัสสาวะไหลออกเองจึงไม่ต้องสวน · จะถูกถ้าชาย 50 ปี urethra มีมะเร็งแต่ไม่อยากติดถุง ศัลยแพทย์สร้างถุงจาก right colon และทำรูเล็กที่สะดือไว้สวน",
  "E":"Hyponatremic hyperkalemic acidosis เป็นลักษณะของ <b>jejunum</b> ที่ปล่อย Na และ Cl ออกและดูด K กลับ — ileum ไม่ทำให้เกิด · จะถูกถ้าชาย 70 ปีที่ ileum และ colon เสียหายจากรังสี ต้องใช้ jejunal conduit แล้วซึม Na ต่ำ K สูง"})

upd(133,
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — EAU MIBC 2025 ระบุมะเร็งที่ขอบ urethra และไต/ตับเสื่อมเป็นข้อห้ามของ continent diversion สอดคล้องกับสไลด์หน้า 67 · ชีทหน้า 12 ว่า neobladder 'คุณภาพชีวิตดีกว่า' โดยไม่ระบุข้อห้าม และ EAU ยังไม่พบว่าแบบใดเหนือกว่าชัดเจน",
 variants=["หญิง 64 ปีมะเร็งลาม urethra ไตปกติ ไม่อยากติดถุง → continent cutaneous pouch ร่วม urethrectomy",
  "ชาย 70 ปี cirrhosis Child B ต้องทำ cystectomy → ileal conduit เพราะเสี่ยง ammonia คั่ง",
  "ชาย 62 ปี frozen section ขอบ urethra พบมะเร็งระหว่างผ่าตัด → urethrectomy เปลี่ยนจาก neobladder",
  "ชาย 68 ปี creatinine 2.5 จากก้อนอุด ureter หลังใส่ nephrostomy ลดเหลือ 1.0 → ทำ continent diversion ได้"],
 wrong={
  "B":"Continent cutaneous pouch ไม่พึ่ง urethra จึงใช้ได้แม้ urethra มีมะเร็ง แต่ใช้ลำไส้ยาวและเก็บปัสสาวะนาน ห้ามในไตเสื่อม · จะถูกถ้าชาย 55 ปีมะเร็งลาม prostatic urethra creatinine 0.8 mg/dL มือคล่อง และไม่อยากติดถุง",
  "D":"Ureterosigmoidostomy ให้ปัสสาวะปนอุจจาระใน sigmoid ดูดกลับมาก → acidosis รุนแรง ห้ามในไตเสื่อม และเสี่ยงมะเร็งลำไส้ที่รอยต่อ · จะถูกถ้าชาย 20 ปี bladder exstrophy ซ่อมล้มเหลวหลายครั้ง ไตปกติ หูรูดทวารหนักดี และไม่ยอมติดถุง",
  "E":"Augmentation ileocystoplasty เย็บลำไส้<b>เสริม</b>กระเพาะปัสสาวะเดิม ไม่ได้ตัดออก จึงใช้กับมะเร็งไม่ได้ และดูดกลับมากในไตเสื่อม · จะถูกถ้าเด็ก 12 ปี neurogenic bladder จาก myelomeningocele ความจุน้อย ความดันสูง ไตปกติ ยาไม่ได้ผล"})
upd(131, wrong={"E":"Ureterosigmoidostomy ต่อ ureter เข้า sigmoid ปัสสาวะออกปนอุจจาระ ไม่ต้องติดถุง แต่เสี่ยง acidosis, pyelonephritis และมะเร็งลำไส้ที่รอยต่อ · จะถูกถ้าเด็ก bladder exstrophy ในพื้นที่ที่หาถุง stoma ไม่ได้ ไตปกติ หูรูดทวารหนักดี"})
upd(132, wrong={"C":"Hypochloremic hypokalemic alkalosis เกิดจาก<b>กระเพาะอาหาร</b>ที่เสีย HCl ไปกับปัสสาวะ — ileum ถ้าก่อปัญหาเป็น hyperchloremic acidosis · จะถูกถ้าเด็ก 10 ปีที่ทำ augmentation ด้วยกระเพาะอาหาร แล้วอาเจียน Cl ต่ำ HCO3 สูง",
 "D":"สวนผ่าน stoma เป็นระยะคือ <b>continent cutaneous pouch</b> ที่มีกลไกกันรั่ว — conduit ไม่มีที่เก็บ ปัสสาวะไหลออกเองจึงไม่ต้องสวน · จะถูกถ้าชาย 50 ปี urethra มีมะเร็งแต่ไม่อยากติดถุง ศัลยแพทย์สร้างถุงจาก right colon มีรูเล็กที่สะดือไว้สวน"})
save(Q, OUT)

mk(Q, 134, ['s12'],
 stem="A 68-year-old man with painless gross hematuria has a 5-cm solid papillary tumor on the bladder dome at cystoscopy. Upper tract imaging is normal. Which step should be avoided in managing this tumor?",
 opts=["Transurethral resection including detrusor muscle in the specimen",
       "Repeat transurethral resection if detrusor muscle is absent",
       "Open suprapubic cystotomy to excise the tumor",
       "Cystoscopic surveillance at regular intervals after resection",
       "Cross-sectional staging imaging if muscle invasion is confirmed"],
 interp="ชาย 68 ปี hematuria ไม่เจ็บ ก้อน papillary 5 cm ที่ dome → ถามสิ่งที่<b>ไม่ควรทำ</b> (คำปฏิเสธ) หลักคือเริ่มที่ <b>TURBT</b> และห้ามเปิดกระเพาะปัสสาวะทาง suprapubic เข้าไปตัดก้อนเพราะ seeding",
 why="ก้อนในกระเพาะปัสสาวะทุกขนาดเริ่มที่ <b>TURBT</b> ซึ่งเป็นทั้งการวินิจฉัย (grade + ความลึก) และการรักษา — ก้อนใหญ่ตัดเป็นชิ้น ให้ได้ <b>detrusor muscle</b> ในชิ้นเนื้อ ถ้าไม่มี detrusor ตัดไม่หมด หรือเป็น T1 ต้อง <b>re-TUR ใน 2–6 สัปดาห์</b> · <b>ห้ามเปิดกระเพาะปัสสาวะทาง suprapubic เข้าไปตัดก้อน</b> เพราะ urothelial carcinoma หลุดเซลล์ง่ายและฝังตัวได้ดี → กระจายในเชิงกราน เกิด<b>มะเร็งที่แผลผ่าตัด</b>ภายหลัง และไม่ได้ข้อมูลระยะดีกว่า TURBT · การผ่าเปิดมีที่ใช้เฉพาะ <b>partial cystectomy</b> แบบ en bloc ขอบ 2 cm ในก้อนเดี่ยวที่ dome ไม่มี CIS หรือ radical cystectomy เมื่อเป็น MIBC · หลังเก็บกระเพาะปัสสาวะไว้ต้อง cystoscopy ติดตามเป็นระยะ · ชีทหน้า 12 <b>\"ไม่ควรจะเปิดกระเพาะปัสสาวะทางเหนือหัวหน่าวเข้าไปตัดก้อนมะเร็ง\"</b>",
 wrong={
  "A":"ข้อความถูก: TURBT เป็นขั้นแรกทั้งวินิจฉัยและรักษา ก้อนใหญ่ตัดเป็นชิ้นและส่งฐานก้อนให้มี <b>detrusor muscle</b> เพื่อบอกว่าลามถึงกล้ามเนื้อหรือไม่ — ถ้าไม่มี detrusor อาจ understage จึงเป็นสิ่งที่ต้องทำ ไม่ใช่สิ่งที่ควรเลี่ยง",
  "B":"ข้อความถูก: EAU แนะนำ <b>re-TUR ใน 2–6 สัปดาห์</b> เมื่อชิ้นเนื้อไม่มี detrusor ตัดไม่หมด หรือเป็น T1 เพราะพบเนื้องอกเหลือบ่อยและบางรายถูกยกระดับเป็น MIBC — จึงเป็นขั้นตอนที่ควรทำ",
  "D":"ข้อความถูก: เมื่อเก็บกระเพาะปัสสาวะไว้ มะเร็งกลับเป็นซ้ำบ่อย จึงต้อง <b>cystoscopy ติดตามเป็นระยะ</b> ครั้งแรกที่ 3 เดือน ความถี่ตามกลุ่มเสี่ยง (ชีทว่าทุก 3–6 เดือน) — เป็นการดูแลมาตรฐาน",
  "E":"ข้อความถูก: เมื่อพยาธิยืนยันว่าลามถึงกล้ามเนื้อ ต้องทำ <b>CT หรือ MRI เชิงกรานร่วม CT ทรวงอกและช่องท้อง</b> หา node และการกระจายก่อนวางแผน radical cystectomy — เป็นขั้นตอนที่ต้องทำ"},
 trap="ก้อนใหญ่ 5 cm ชวนให้คิดว่าผ่าเปิดตัดได้หมดกว่าส่องกล้อง และคำว่า 'should be avoided' ทำให้สลับไปเลือกขั้นตอนมาตรฐาน · หลัก: มะเร็ง urothelium <b>ฝังตัวได้</b> → เริ่มที่ TURBT เสมอ ผ่าเปิดได้เฉพาะ partial/radical cystectomy แบบ en bloc",
 summary=["<b>ห้าม open suprapubic cystotomy เข้าไปตัดก้อน</b> → seeding ที่แผลผ่าตัดและเชิงกราน",
  "ก้อนทุกขนาดเริ่มที่ <b>TURBT</b> = วินิจฉัย (grade, ความลึก) + รักษา · ต้องมี detrusor muscle ในชิ้นเนื้อ",
  "Re-TUR ใน 2–6 สัปดาห์: ไม่มี detrusor · ตัดไม่หมด · T1",
  "Partial cystectomy: ก้อนเดี่ยวที่ dome ไม่มี CIS ขอบ 2 cm แบบ en bloc · ผู้ป่วยที่เหมาะมีน้อย",
  "ลามกล้ามเนื้อ → staging CT/MRI + CT ทรวงอก → neoadjuvant cisplatin + radical cystectomy",
  "เก็บกระเพาะปัสสาวะไว้ → cystoscopy ติดตามเป็นระยะ (ชีท: ทุก 3–6 เดือน)",
  "Palliative RT: intractable hematuria · ปวดกระดูกจากมะเร็งกระจาย"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 12 เขียนชัดว่าไม่ควรเปิดกระเพาะปัสสาวะทางเหนือหัวหน่าวเข้าไปตัดก้อน ตรงกับหลักกัน tumor seeding และ EAU NMIBC 2025 ที่ให้ TURBT เป็นขั้นแรก · ชีทใช้คำ superficial และ stage A–D แบบเก่า ปัจจุบันแบ่ง NMIBC/MIBC ตาม TNM",
 mnemonic="<b>'Bladder CA: Scope ก่อน ไม่ Scalpel — เปิดถุง = หว่านเมล็ด'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — TURB; AUA/SUO Guideline on Diagnosis and Treatment of Non-Muscle Invasive Bladder Cancer 2024; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชาย 60 ปีก้อนเดี่ยว 3 cm ที่ dome ลามกล้ามเนื้อ ไม่มี CIS ที่อื่น → partial cystectomy แบบ en bloc ขอบ 2 cm ได้",
  "ชาย 72 ปีหลัง TURBT ชิ้นเนื้อเป็น T1 high grade ไม่มี detrusor → re-TUR ใน 2–6 สัปดาห์",
  "ชาย 80 ปี MIBC แพร่กระจาย เลือดออกจากก้อนจนต้องให้เลือดซ้ำ → palliative radiotherapy เพื่อหยุดเลือด",
  "ชายเคยผ่าเปิดตัดก้อนในกระเพาะปัสสาวะ 1 ปีก่อน มีก้อนแข็งใต้แผลหน้าท้อง → มะเร็งฝังตัวที่แผลผ่าตัด"])
save(Q, OUT)

mk(Q, 135, ['s13'],
 stem="A 63-year-old man with urothelial carcinoma of the bladder now has multiple lung and liver metastases. He is fully active, and his creatinine clearance is 80 mL/min. Which initial treatment is most appropriate?",
 opts=["Radical cystectomy with extended pelvic lymphadenectomy",
       "Intravesical BCG induction followed by maintenance",
       "Transurethral resection followed by intravesical mitomycin C",
       "Cisplatin-based systemic combination chemotherapy",
       "Best supportive care with palliative pelvic radiotherapy alone"],
 interp="UC กระเพาะปัสสาวะกระจายไปปอดและตับ ผู้ป่วยแข็งแรงเต็มที่และไตดี (cisplatin-eligible) → ถามการรักษาเริ่มต้น หลักคือโรคแพร่กระจาย = <b>systemic therapy</b> ไม่ใช่การรักษาเฉพาะที่",
 why="มะเร็ง urothelium ที่<b>แพร่กระจายไปอวัยวะอื่น</b>เป็นโรคทั้งร่างกาย การผ่าตัดหรือยาหยอดในกระเพาะปัสสาวะไม่เพิ่มการรอดชีวิต ต้องใช้ <b>systemic therapy</b> · เกณฑ์ <b>cisplatin-eligible</b>: ECOG 0–1, CrCl ≥ 60 mL/min, ไม่มี hearing loss หรือ neuropathy ≥ grade 2 และไม่มี heart failure NYHA III ขึ้นไป · ผู้ป่วยในโจทย์ผ่านทุกข้อ → <b>cisplatin-based</b> คือ <b>gemcitabine + cisplatin</b> หรือ <b>ddMVAC</b> (± nivolumab) ถ้าตอบสนองหรือโรคคงที่ให้ <b>avelumab maintenance</b> ต่อ · ปัจจุบัน EAU/NCCN 2025 ให้ <b>enfortumab vedotin + pembrolizumab</b> เป็น first-line ที่แนะนำที่สุดไม่ว่าใช้ cisplatin ได้หรือไม่ (EV-302 รอดชีวิตมัธยฐานราว 31 vs 16 เดือน) · ไม่ fit cisplatin → carboplatin-based · ชีทหน้า 13 <b>\"มะเร็งที่อยู่ stage D2 ถ้าผู้ป่วยยังแข็งแรงอยู่อาจเลือกให้ palliative chemotherapy\"</b>",
 wrong={
  "A":"Radical cystectomy เป็นมาตรฐานของ MIBC ที่<b>ยังไม่แพร่กระจาย</b> ร่วม neoadjuvant cisplatin — เมื่อมี metastasis ในปอดและตับ การตัดกระเพาะปัสสาวะไม่เพิ่มการรอดชีวิต · จะถูกถ้าชาย 63 ปี MIBC cT2N0M0 แข็งแรงดี หลังได้ neoadjuvant gemcitabine-cisplatin ครบ",
  "B":"Intravesical BCG ใช้ใน <b>NMIBC</b> ความเสี่ยงสูงและ CIS ยาออกฤทธิ์เฉพาะเยื่อบุกระเพาะปัสสาวะ ไม่ถึงก้อนในปอดและตับ · จะถูกถ้าชาย 63 ปีหลัง TURBT ชิ้นเนื้อเป็น T1 high grade ร่วม CIS ไม่มีการกระจาย",
  "C":"TURBT + mitomycin C ครั้งเดียวหลังผ่าตัดใช้กับ <b>NMIBC ความเสี่ยงต่ำ</b> ลดการกลับเป็นซ้ำในกระเพาะปัสสาวะ ไม่มีผลต่อโรคที่กระจาย · จะถูกถ้าชาย 63 ปีมีก้อน papillary เดี่ยว 1 cm ลักษณะ low grade และไม่มีการกระจาย",
  "E":"การดูแลแบบประคับประคองร่วม palliative RT เหมาะกับผู้ที่<b>ไม่ fit กับ systemic therapy ใด ๆ</b> — ผู้ป่วยในโจทย์ทำกิจกรรมได้เต็มที่และไตดี · จะถูกถ้าชาย 85 ปี ECOG 4 นอนติดเตียง ไตวายระยะท้าย และมีเลือดออกจากก้อนในกระเพาะปัสสาวะ"},
 trap="เห็นคำว่า bladder cancer แล้วนึกถึงการผ่าตัดหรือยาหยอดตามความเคยชิน — ต้องดู stage ก่อน: <b>M1 = systemic</b> · BCG/mitomycin ใช้เฉพาะ NMIBC และ cystectomy ใช้ใน MIBC ที่ยังไม่กระจาย",
 summary=["<b>UC แพร่กระจาย + fit → systemic therapy</b> ไม่ใช่การรักษาเฉพาะที่",
  "Cisplatin-eligible: ECOG 0–1 · CrCl ≥ 60 mL/min · ไม่มี hearing loss หรือ neuropathy ≥ grade 2 · ไม่มี NYHA III ขึ้นไป",
  "Cisplatin-based: gemcitabine + cisplatin หรือ ddMVAC (± nivolumab) → ตอบสนองหรือคงที่ให้ avelumab maintenance",
  "First-line ที่แนะนำที่สุดปัจจุบัน: <b>enfortumab vedotin + pembrolizumab</b> (EV-302)",
  "ไม่ fit cisplatin → carboplatin-based หรือ EV + pembrolizumab · ไม่ fit ยาใดเลย → BSC + palliative RT",
  "Intravesical BCG/mitomycin = NMIBC · radical cystectomy = MIBC ที่ไม่กระจาย",
  "ชีทหน้า 13: systemic chemotherapy ที่นิยมขณะนั้นคือ MVAC (methotrexate, vinblastine, Adriamycin, cisplatin)"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูงในบรรดาช้อยที่ให้ — ชีทหน้า 13 ให้ palliative chemotherapy ใน stage D2 ที่แข็งแรง · จุดต่าง: ชีทใช้ MVAC แบบเดิม ปัจจุบันใช้ gemcitabine-cisplatin หรือ ddMVAC และ EAU 2025/NCCN 2025 ให้ enfortumab vedotin + pembrolizumab เป็น first-line ที่แนะนำที่สุด",
 mnemonic="<b>'M1 ต้องรักษาทั้งตัว — GC/ddMVAC หรือ EV-P'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Systemic therapy for metastatic disease; NCCN Guidelines Bladder Cancer v.2025; Powles T, et al. EV-302, N Engl J Med 2024",
 variants=["ชาย 70 ปี UC กระจายไปกระดูก ECOG 1 CrCl 40 mL/min → ไม่ fit cisplatin ให้ EV + pembrolizumab หรือ carboplatin-based",
  "ชาย 66 ปีหลัง gemcitabine-cisplatin 6 รอบ ก้อนในปอดยุบลง → avelumab maintenance",
  "ชาย 58 ปี MIBC cT3N0M0 แข็งแรง → neoadjuvant cisplatin-based แล้ว radical cystectomy",
  "ชาย 75 ปี UC กระจาย มีหูตึง grade 2 อยู่เดิม → หลีกเลี่ยง cisplatin"])
save(Q, OUT)

mk(Q, 136, [69, 's26'],
 stem="A 28-year-old man notices a painless, firm mass in his right testis that does not transilluminate. Which statement about his most likely disease is correct?",
 opts=["It is one of the most curable solid malignancies",
       "It most often arises from Leydig cells of the testis",
       "It typically spreads first to the inguinal lymph nodes",
       "Its peak incidence occurs in men older than sixty years",
       "Transscrotal needle biopsy is the preferred diagnostic step"],
 interp="ชายวัยหนุ่มมีก้อนแข็งในอัณฑะ ไม่เจ็บ ส่องไฟไม่ผ่าน = <b>testicular germ cell tumor</b> จนกว่าจะพิสูจน์ได้ว่าไม่ใช่ → ถามข้อเท็จจริงของโรค: พบบ่อยวัย 20–40 และหายขาดได้สูง",
 why="ก้อนแข็งในอัณฑะที่ไม่เจ็บในชายอายุ 20–40 ปีต้องคิดถึง <b>testicular cancer</b> ก่อน — เป็น<b>มะเร็ง solid ที่พบบ่อยที่สุดในชายหนุ่ม</b> แม้อุบัติการณ์รวมต่ำ · ราว <b>95% เป็น germ cell tumor</b> (seminoma, nonseminoma) · เป็น<b>หนึ่งใน solid tumor ที่หายขาดได้มากที่สุด</b> อัตรารอดรวมเกิน 95% เพราะเซลล์<b>ไวต่อ cisplatin</b> และรังสี (seminoma) มี tumor marker (AFP, β-hCG, LDH) ช่วยติดตาม และรักษาแบบ <b>multimodality</b>: radical inguinal orchiectomy → surveillance, BEP, RT หรือ RPLND ตามชนิดและระยะ · น้ำเหลืองไป <b>retroperitoneal (paraaortic) node</b> ก่อน ไม่ไปขาหนีบ · วินิจฉัยด้วย ultrasound + marker แล้ว<b>ตัดทางขาหนีบ</b> ห้ามเจาะผ่านถุงอัณฑะ · สไลด์หน้า 69 ไฮไลต์ <b>\"most curable solid neoplasms\"</b>",
 wrong={
  "B":"Leydig cell tumor เป็น <b>sex cord-stromal tumor</b> พบราว 1–3% ส่วนใหญ่ไม่ร้าย อาจสร้างฮอร์โมนจนนมโตหรือเข้าวัยหนุ่มก่อนวัย — ก้อนอัณฑะในชายหนุ่มราว 95% เป็น germ cell · จะถูกถ้าเด็กชาย 7 ปีมีก้อนอัณฑะเล็ก ขนหัวหน่าวขึ้นและโตเร็วผิดวัย",
  "C":"อัณฑะเจริญจากหลังช่องท้อง น้ำเหลืองตาม testicular vessels ไป <b>retroperitoneal paraaortic node</b> ก่อน ไปขาหนีบเฉพาะเมื่อแนวน้ำเหลืองถูกรบกวน · จะถูกถ้าชาย 65 ปีมีแผลก้อนที่ glans penis (penile SCC)",
  "D":"ก้อนอัณฑะในชายอายุเกิน 60 ปี สาเหตุที่พบบ่อยที่สุดคือ <b>testicular lymphoma</b> ไม่ใช่ germ cell tumor ที่พบมากวัย 20–40 ปี · จะถูกถ้าชาย 68 ปีมีก้อนอัณฑะสองข้าง ร่วมกับไข้ น้ำหนักลด และต่อมน้ำเหลืองโตทั่วตัว",
  "E":"การเจาะผ่านถุงอัณฑะทำลายแนวน้ำเหลืองเดิม เสี่ยงมะเร็งฝังที่ถุงอัณฑะและกระจายไปขาหนีบ — มาตรฐานคือ <b>radical inguinal orchiectomy</b> หลัง ultrasound และ marker · ไม่มีสถานการณ์ใดที่ก้อนแข็งสงสัย germ cell tumor ควรวินิจฉัยด้วย transscrotal biopsy เพราะเสี่ยง seeding"},
 trap="จำปนกับมะเร็งองคชาตที่ไปขาหนีบ หรือคิดว่าต้องเจาะชิ้นเนื้อก่อนเหมือนมะเร็งอื่น — อัณฑะกำเนิดจากหลังช่องท้อง น้ำเหลืองไป paraaortic และวินิจฉัยด้วย inguinal orchiectomy",
 summary=["<b>ก้อนแข็งไม่เจ็บในอัณฑะ ชาย 20–40 ปี = germ cell tumor จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b>",
  "หนึ่งใน solid tumor ที่<b>หายขาดได้มากที่สุด</b> อัตรารอดรวม &gt;95% · ไวต่อ cisplatin",
  "Germ cell ราว 95% (seminoma ราวครึ่งหนึ่ง) · sex cord-stromal (Leydig, Sertoli) ส่วนน้อย · ชายสูงอายุนึกถึง lymphoma",
  "น้ำเหลือง → <b>retroperitoneal paraaortic node</b> ก่อน · ไม่ไปขาหนีบถ้าไม่เคยผ่าถุงอัณฑะ",
  "Work-up: scrotal ultrasound + AFP, β-hCG, LDH → <b>radical inguinal orchiectomy</b> · ห้าม transscrotal",
  "Multimodality: orchiectomy + surveillance, BEP, RT หรือ RPLND ตามชนิดและระยะ",
  "สไลด์หน้า 69: Incidence 2-4 : 100,000 · Highest incidence: age 20-40 · Multimodality treatment"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 69 ไฮไลต์ 'age 20-40' และ 'most curable solid neoplasms' ตรงกับ EAU Testicular Cancer 2025 · ชีทหน้า 26 เขียนอายุ 20–34 ปีและ seminoma ราว 40% ขณะที่ข้อมูลปัจจุบัน seminoma ราวครึ่งหนึ่ง ตัวเลขเหล่านี้ไม่ใช่จุดตัดสินคำตอบ",
 mnemonic="<b>'Testis CA = Young · Curable · Paraaortic · ตัดทางขาหนีบ'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines Testicular Cancer v.2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Neoplasms of the testis",
 variants=["ชาย 25 ปีก้อนอัณฑะ AFP สูง แต่ชิ้นเนื้อเป็น seminoma ล้วน → รักษาแบบ nonseminoma เพราะ seminoma แท้ไม่สร้าง AFP",
  "ชาย 32 ปีก้อนอัณฑะร่วมกับนมโต β-hCG สูงมาก → germ cell tumor ที่มีส่วน choriocarcinoma",
  "ชาย 30 ปีเคยผ่าตัดถุงอัณฑะมาก่อน แล้วเป็นมะเร็งอัณฑะข้างนั้น → ต้องประเมินต่อมน้ำเหลืองขาหนีบด้วย"])
save(Q, OUT)
upd(135, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูงในบรรดาช้อยที่ให้ — ชีทหน้า 13 ให้ palliative chemotherapy ใน stage D2 ที่แข็งแรง · จุดต่าง: ชีทใช้ MVAC เดิม ปัจจุบันใช้ gemcitabine-cisplatin หรือ ddMVAC และ EAU/NCCN 2025 ให้ EV + pembrolizumab เป็น first-line ที่แนะนำที่สุด",
 wrong={"A":"Radical cystectomy เป็นมาตรฐานของ MIBC ที่<b>ยังไม่แพร่กระจาย</b> — เมื่อมี metastasis ในปอดและตับ การตัดกระเพาะปัสสาวะไม่เพิ่มการรอดชีวิต · จะถูกถ้าชาย 63 ปี MIBC cT2N0M0 แข็งแรงดี หลังได้ neoadjuvant gemcitabine-cisplatin ครบ"})
upd(136, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 69 ไฮไลต์ 'age 20-40' และ 'most curable solid neoplasms' ตรงกับ EAU Testicular Cancer 2025 · ชีทหน้า 26 เขียนอายุ 20–34 ปีและ seminoma ราว 40% ขณะที่ปัจจุบัน seminoma ราวครึ่งหนึ่ง แต่ไม่ใช่จุดตัดสินคำตอบ",
 wrong={"E":"การเจาะผ่านถุงอัณฑะทำลายแนวน้ำเหลืองเดิม เสี่ยงมะเร็งฝังที่ถุงอัณฑะและกระจายไปขาหนีบ — มาตรฐานคือ <b>radical inguinal orchiectomy</b> · ไม่มีสถานการณ์ใดที่ก้อนสงสัย germ cell tumor ควรวินิจฉัยด้วย transscrotal biopsy เพราะเสี่ยง seeding"})
save(Q, OUT)

mk(Q, 137, [69],
 stem="A 24-year-old man undergoes right radical inguinal orchiectomy for a nonseminomatous germ cell tumor. Staging shows retroperitoneal lymphadenopathy and several small lung nodules, with only mildly elevated postoperative tumor markers. Which statement best describes his prognosis?",
 opts=["Cure is unlikely, so treatment should aim at palliation only",
       "Median survival is about one year despite systemic therapy",
       "Most patients are cured with cisplatin-based chemotherapy",
       "Cure is possible only by complete resection of the lung nodules",
       "Prognosis depends mainly on the size of the primary tumor"],
 interp="NSGCT กระจายไป retroperitoneal node และปอด marker สูงเล็กน้อย = IGCCCG <b>good risk</b> → ถามพยากรณ์โรค หลักคือแม้กระจายแล้วก็<b>หายขาดได้สูง</b>ด้วย cisplatin-based chemotherapy + multimodality",
 why="มะเร็งอัณฑะต่างจาก solid tumor อื่นตรงที่<b>แม้แพร่กระจายแล้วก็ยังหายขาดได้</b> เพราะ germ cell ไวต่อ <b>cisplatin</b> มาก · metastatic GCT แบ่งกลุ่มตาม <b>IGCCCG</b>: nonseminoma <b>good risk</b> = primary ที่อัณฑะหรือ retroperitoneum, ไม่มี visceral metastasis นอกปอด, AFP &lt;1,000 ng/mL, β-hCG &lt;5,000 IU/L, LDH &lt;1.5 เท่า ULN → <b>5-year OS ราว 95%</b> · intermediate ราว 90% · poor risk (mediastinal primary, กระจายไปตับ กระดูก สมอง หรือ marker สูงมาก) ราว 65–70% · good risk ให้ <b>BEP 3 รอบ</b> (หรือ EP 4 รอบ) แล้วตัด residual mass &gt;1 cm (post-chemotherapy RPLND, ก้อนปอด) = <b>multimodality</b> · ผู้ป่วยในโจทย์กระจายแค่ node และปอด marker สูงเล็กน้อย จึงเป็น good risk · สไลด์หน้า 69 <b>\"Multimodality treatment\"</b>",
 wrong={
  "A":"มองแบบ solid tumor ทั่วไปที่ stage IV = ประคับประคอง — ใช้ไม่ได้กับ germ cell tumor ที่แม้กระจายก็หายขาดได้ส่วนใหญ่ · จะถูกถ้าชาย 28 ปี GCT กลับเป็นซ้ำหลัง cisplatin, salvage และ high-dose chemotherapy ร่วม stem cell rescue แล้ว และผ่าตัดไม่ได้",
  "B":"Median survival ราว 1 ปีเป็นพยากรณ์ของ solid tumor ระยะแพร่กระจายหลายชนิด — GCT good risk รอดระยะยาวราว 95% · จะถูกถ้าชาย 60 ปี pancreatic adenocarcinoma กระจายไปตับ แข็งแรงพอได้ FOLFIRINOX",
  "D":"ก้อนปอดใน GCT ส่วนใหญ่ยุบด้วยเคมีบำบัด — ให้ chemo ก่อน แล้วตัดเฉพาะ<b>ก้อนที่เหลือ</b> (necrosis, teratoma หรือมะเร็งเหลือ) · จะถูกถ้าชาย 50 ปีหลังตัด leiomyosarcoma ที่ต้นขา มีก้อนปอด 2 ก้อนที่ตัดออกได้หมด",
  "E":"IGCCCG ใช้<b>ตำแหน่ง primary ตำแหน่ง metastasis และระดับ marker</b> ไม่ใช่ขนาดก้อนที่อัณฑะ · จะถูกถ้าชาย 30 ปี seminoma stage I ไม่มีการกระจาย ถามโอกาสกลับเป็นซ้ำระหว่าง surveillance (ก้อน &gt;4 cm เป็นตัวพยากรณ์หลัก)"},
 trap="ติดภาพว่า 'กระจายไปปอด = ระยะสุดท้าย' แบบมะเร็งอื่น — germ cell tumor ไวต่อ cisplatin มาก แม้ stage III ก็หายขาดได้ส่วนใหญ่ · พยากรณ์ใช้ IGCCCG (ตำแหน่ง primary, visceral metastasis, marker) ไม่ใช่ขนาดก้อน",
 summary=["<b>GCT แพร่กระจายยังหายขาดได้</b> — ไวต่อ cisplatin มาก",
  "IGCCCG nonseminoma good risk: primary ที่อัณฑะ/retroperitoneum · ไม่มี visceral mets นอกปอด · AFP &lt;1,000 · β-hCG &lt;5,000 · LDH &lt;1.5×ULN",
  "5-year OS (IGCCCG 2021): good ราว 96% · intermediate ราว 89% · poor ราว 67%",
  "Poor risk: mediastinal primary · mets ตับ กระดูก สมอง · marker สูงมาก",
  "Good risk → <b>BEP 3 รอบ</b> หรือ EP 4 รอบ · residual mass &gt;1 cm → ตัดออก (post-chemo RPLND)",
  "ตัวพยากรณ์ = ตำแหน่ง primary + ตำแหน่ง metastasis + marker หลังตัดอัณฑะ ไม่ใช่ขนาดก้อน",
  "สไลด์หน้า 69: One of the most curable solid neoplasms · Multimodality treatment"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 69 ระบุ most curable และ multimodality treatment ตรงกับ IGCCCG update 2021 และ EAU Testicular Cancer 2025 · สไลด์ไม่ได้แยกกลุ่มเสี่ยง คำว่า 'most patients' จริงทั้ง good และ intermediate risk แต่ poor risk รอดราว 67%",
 mnemonic="<b>'Germ cell = Germ of hope — กระจายแล้วยังหาย'</b>",
 guide="IGCCCG Update Consortium — Gillessen S, et al. J Clin Oncol 2021 (nonseminoma) and Beyer J, et al. J Clin Oncol 2021 (seminoma); EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines Testicular Cancer v.2025",
 variants=["ชาย 26 ปี NSGCT หลัง BEP 3 รอบ marker ปกติ เหลือก้อน retroperitoneum 3 cm → post-chemotherapy RPLND (อาจเป็น teratoma)",
  "ชาย 30 ปี NSGCT primary ที่ mediastinum → poor risk แม้ marker ต่ำ",
  "ชาย 35 ปี seminoma กระจายไปตับ → intermediate risk (seminoma ไม่มีกลุ่ม poor risk)",
  "ชาย 22 ปี NSGCT กระจายไปสมอง β-hCG สูงมาก → poor risk รอด 5 ปีราว 2 ใน 3"])
save(Q, OUT)

mk(Q, 138, [70],
 stem="A 30-year-old man had orchiopexy for an undescended testis at age 8. What is true about his testicular cancer risk?",
 opts=["It is eliminated, so testicular self-examination is unnecessary",
       "It is unchanged from that of a testis left undescended",
       "It is increased only in the contralateral descended testis",
       "It is reduced but persists, and the testis can be examined",
       "It is increased to roughly fifty times that of other men"],
 interp="ชาย 30 ปีเคยทำ orchiopexy ตอน 8 ขวบ → ถามความเสี่ยงมะเร็งอัณฑะหลังผ่าตัด หลักคือ orchiopexy <b>ลดแต่ไม่ลบ</b>ความเสี่ยง (เหลือราว 2–3 เท่า) และย้ายอัณฑะมาอยู่ในที่คลำตรวจได้",
 why="อัณฑะที่ไม่ลงถุงมีความผิดปกติของ germ cell มาแต่กำเนิด (<b>testicular dysgenesis</b>) จึงเพิ่มความเสี่ยงมะเร็งราว <b>4–6 เท่า</b> · การเอาอัณฑะลงถุง<b>ไม่ได้แก้ความผิดปกติของเซลล์</b> จึงป้องกันมะเร็งไม่ได้ แต่ลดความเสี่ยงเหลือราว <b>2–3 เท่า</b> โดยเฉพาะเมื่อทำก่อนวัยหนุ่ม (cohort สวีเดน: ผ่าก่อนอายุ 13 ปี RR ราว 2.2 · หลัง 13 ปี ราว 5.4) และย้ายอัณฑะมาอยู่ใน<b>ถุงอัณฑะที่คลำตรวจได้</b> → พบก้อนได้เร็ว · ปัจจุบันแนะนำผ่าตัดช่วงอายุ <b>6–18 เดือน</b> เพื่อรักษาภาวะเจริญพันธุ์และลดความเสี่ยง · อัณฑะข้างที่ลงปกติก็เสี่ยงเพิ่มเล็กน้อย · ผู้ป่วยในโจทย์ผ่าตอน 8 ขวบ ยังเสี่ยงกว่าคนทั่วไปและควร<b>ตรวจอัณฑะด้วยตนเองสม่ำเสมอ</b> · สไลด์หน้า 70 ไฮไลต์ <b>\"can’t prevent carcinogenesis\"</b>",
 wrong={
  "A":"Orchiopexy ไม่แก้ความผิดปกติของ germ cell ที่มีมาแต่กำเนิด ความเสี่ยงจึงไม่หาย และประโยชน์หลักคือทำให้<b>คลำตรวจได้</b> · ไม่มีสถานการณ์ใดที่ orchiopexy ทำให้ความเสี่ยงหมดไปจนไม่ต้องตรวจ เพราะความผิดปกติอยู่ในเนื้ออัณฑะเอง",
  "B":"ความเสี่ยงใกล้เคียงอัณฑะที่ไม่ได้ผ่าตัด (ราว 5 เท่า) ใช้กับผู้ที่<b>ผ่าหลังวัยหนุ่ม</b> — ผ่าตอน 8 ขวบยังได้ประโยชน์ลดความเสี่ยง · จะถูกถ้าชาย 30 ปีเคยทำ orchiopexy ตอนอายุ 16 ปี",
  "C":"ข้างที่ลงปกติเสี่ยงเพิ่มเล็กน้อยจริง แต่ข้างที่เคยไม่ลงถุงเสี่ยง<b>มากกว่า</b> คำว่า 'only' จึงผิด · จะถูกถ้าชาย 30 ปีเคยถูกตัดอัณฑะข้างที่ไม่ลงถุงออกตอนเด็ก เหลือเพียงข้างที่ลงปกติ",
  "E":"ตัวเลขสูงระดับนี้มาจากข้อมูลเก่าที่ประเมินเกินจริง ปัจจุบันอัณฑะไม่ลงถุงที่ไม่ได้รักษาเสี่ยงราว 4–6 เท่า · ไม่มีสถานการณ์ใดที่หลัง orchiopexy ความเสี่ยงสูงถึงราว 50 เท่า เพราะแม้ไม่ผ่าตัดเลยก็ยังราว 4–6 เท่า"},
 trap="ติดภาพว่า 'ผ่าแล้วหาย' หรือจำตัวเลขเก่า 10–50 เท่า — orchiopexy <b>ไม่แก้ dysgenesis</b> แค่ลดความเสี่ยงเหลือ 2–3 เท่าและทำให้คลำได้ · ผ่ายิ่งเร็วยิ่งได้ประโยชน์",
 summary=["<b>Orchiopexy ลดแต่ไม่ลบความเสี่ยง: 4–6 เท่า → ราว 2–3 เท่า</b>",
  "ประโยชน์ด้านมะเร็ง = อัณฑะอยู่ในถุง <b>คลำตรวจได้</b> → ตรวจตัวเองพบก้อนเร็ว",
  "ผ่าก่อนวัยหนุ่มดีกว่า: ก่อน 13 ปี RR ราว 2.2 · หลัง 13 ปี ราว 5.4",
  "ปัจจุบันผ่าช่วง 6–18 เดือน → รักษาภาวะเจริญพันธุ์ + ลดความเสี่ยง",
  "อัณฑะข้างที่ลงปกติเสี่ยงเพิ่มเล็กน้อย",
  "ปัจจัยเสี่ยงอื่นบนสไลด์: White race · ประวัติตนเอง/ครอบครัว · Intratubular germ cell neoplasia",
  "สไลด์หน้า 70: Orchiopexy can’t prevent carcinogenesis but reduce risk to 2-3 times and allows clinical surveillance"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 70 ระบุ orchiopexy ป้องกันไม่ได้แต่ลดเหลือ 2–3 เท่าและ allows clinical surveillance ตรงกับ Pettersson NEJM 2007 และ AUA Cryptorchidism 2014 (amended) · ตัวเลข 2–3 เท่าใช้กับผู้ที่ผ่าก่อนวัยหนุ่ม ผ่าช้ากว่านั้นความเสี่ยงใกล้ไม่ได้ผ่า",
 mnemonic="<b>'Pexy = Palpable ไม่ใช่ Prevent'</b>",
 guide="AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Pettersson A, et al. N Engl J Med 2007;356:1835–41",
 variants=["เด็กชาย 1 ปีอัณฑะซ้ายคลำได้ที่ขาหนีบ ไม่ลงถุงเอง → orchiopexy ช่วงนี้ (6–18 เดือน)",
  "ชาย 25 ปีเคยทำ orchiopexy ตอนเด็ก คลำได้ก้อนแข็งที่อัณฑะข้างนั้น → ultrasound + marker แล้ว radical inguinal orchiectomy",
  "ชาย 20 ปีเพิ่งพบว่าอัณฑะข้างหนึ่งอยู่ในช่องท้อง อีกข้างปกติ → orchiectomy ข้างนั้น เพราะหลังวัยหนุ่มแทบไม่มีหน้าที่และเสี่ยงมะเร็ง"])
save(Q, OUT)
upd(137, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 69 ระบุ most curable และ multimodality treatment ตรงกับ IGCCCG update 2021 และ EAU Testicular Cancer 2025 · สไลด์ไม่ได้แยกกลุ่มเสี่ยง 'most patients' จริงทั้ง good และ intermediate risk แต่ poor risk รอดราว 67%",
 wrong={"A":"มองแบบ solid tumor ทั่วไปที่ stage IV = ประคับประคอง — ใช้ไม่ได้กับ germ cell tumor ที่แม้กระจายก็หายขาดได้ส่วนใหญ่ · จะถูกถ้าชาย 28 ปี GCT กลับเป็นซ้ำหลังทั้ง cisplatin และ high-dose chemotherapy ร่วม stem cell rescue และผ่าตัดไม่ได้"})
upd(138, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 70 ระบุ orchiopexy ป้องกันไม่ได้แต่ลดเหลือ 2–3 เท่าและ allows clinical surveillance ตรงกับ Pettersson NEJM 2007 และ AUA 2014 (amended) · 2–3 เท่าใช้กับผู้ที่ผ่าก่อนวัยหนุ่ม ผ่าช้ากว่านั้นใกล้ไม่ได้ผ่า")
save(Q, OUT)

mk(Q, 139, [70, 's26'],
 stem="A 26-year-old man has an untreated undescended right testis. By about how much is his testicular cancer risk increased?",
 opts=["Similar to that of other men","About 2 to 3 times","About 4 to 6 times","About 10 to 50 times","More than 100 times"],
 interp="ชาย 26 ปีอัณฑะขวาไม่ลงถุงและ<b>ไม่เคยรักษา</b> → ถามว่าเสี่ยงมะเร็งอัณฑะเพิ่มกี่เท่า หลักคือ cryptorchidism เพิ่ม <b>4–6 เท่า</b> (2–3 เท่าเป็นตัวเลขหลัง orchiopexy)",
 why="Cryptorchidism เป็นปัจจัยเสี่ยงที่ชัดที่สุดของ testicular germ cell tumor — อัณฑะไม่ลงถุงมี <b>testicular dysgenesis</b> มาแต่กำเนิด ร่วมกับอุณหภูมิในช่องท้องหรือขาหนีบที่สูงกว่าถุงอัณฑะ ทำให้ germ cell เจริญผิดปกติเป็น <b>GCNIS</b> → invasive tumor · meta-analysis ให้ relative risk รวมราว <b>4–6 เท่า</b> (อัณฑะในช่องท้องเสี่ยงกว่าที่ขาหนีบ) · หลัง orchiopexy ก่อนวัยหนุ่มลดเหลือราว <b>2–3 เท่า</b> — เป็นตัวเลขของ<b>ผู้ที่ผ่าตัดแล้ว</b> ไม่ใช่ผู้ป่วยในโจทย์ · ราว 1 ใน 10 ของผู้ป่วยมะเร็งอัณฑะมีประวัติอัณฑะไม่ลงถุง · ตัวเลข 10–50 เท่าเป็นข้อมูลเก่าที่ประเมินสูงเกินจริง · พบอัณฑะไม่ลงถุงหลังวัยหนุ่มและอีกข้างปกติ มักแนะนำ <b>orchiectomy</b> · สไลด์หน้า 70 ไฮไลต์ <b>\"increase risk 4-6 times\"</b>",
 wrong={
  "A":"ความเสี่ยงเท่าคนทั่วไปใช้กับอัณฑะที่<b>ลงถุงแล้วแต่หดขึ้นเป็นครั้งคราว</b> ไม่ใช่อัณฑะที่ไม่เคยลงถุง · จะถูกถ้าชาย 26 ปีมี retractile testis ข้างขวาตั้งแต่เด็ก ดึงลงถุงได้และอยู่ในถุงเป็นส่วนใหญ่",
  "B":"2–3 เท่าคือความเสี่ยง<b>หลัง orchiopexy</b>ก่อนวัยหนุ่ม — ผู้ป่วยในโจทย์ไม่เคยผ่าตัด จึงยังอยู่ที่ราว 4–6 เท่า · จะถูกถ้าชาย 26 ปีเคยทำ orchiopexy อัณฑะขวาตอนอายุ 2 ขวบ",
  "D":"10–50 เท่าเป็นตัวเลขเก่าในชีทหน้า 26 ที่ประเมินสูงเกินจริง สไลด์และข้อมูลปัจจุบันใช้ 4–6 เท่า · จะถูกถ้าชาย 30 ปีเคยตัดอัณฑะซ้ายจากมะเร็ง ถามความเสี่ยงของอัณฑะขวาที่เหลือ (ราว 12 เท่าของคนทั่วไป)",
  "E":"เกิน 100 เท่าไม่ใช่ระดับความเสี่ยงของ cryptorchidism แต่เป็นระดับของ<b>รอยโรคตั้งต้น</b>ที่ราวครึ่งหนึ่งกลายเป็นมะเร็งใน 5 ปี · จะถูกถ้าชาย 30 ปีมีบุตรยาก biopsy อัณฑะพบ GCNIS"},
 trap="ตัวเลข 2–3 เท่าบนสไลด์เดียวกันเป็นของ<b>ผู้ที่ผ่าตัดแล้ว</b> และ 10–50 เท่าเป็นตัวเลขในชีทเก่า · อ่าน stem ว่า untreated → ใช้ <b>4–6 เท่า</b>",
 summary=["<b>Cryptorchidism ไม่ได้รักษา → เสี่ยงมะเร็งอัณฑะราว 4–6 เท่า</b>",
  "หลัง orchiopexy ก่อนวัยหนุ่ม → ราว 2–3 เท่า (ไม่ใช่ 0)",
  "อัณฑะในช่องท้องเสี่ยงกว่าที่ขาหนีบ · ข้างที่ลงปกติเสี่ยงเพิ่มเล็กน้อย",
  "กลไก: testicular dysgenesis + อุณหภูมิสูง → GCNIS → germ cell tumor",
  "พบอัณฑะไม่ลงถุงหลังวัยหนุ่ม อีกข้างปกติ → มักแนะนำ orchiectomy",
  "Retractile testis ไม่เพิ่มความเสี่ยง",
  "ชีทหน้า 26 'มากกว่าถึง 10-50 เท่า' = ตัวเลขเก่า · สไลด์หน้า 70 'increase risk 4-6 times'"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 70 'increase risk 4-6 times' ตรงกับ meta-analysis ปัจจุบันและ EAU Testicular Cancer 2025 · จุดต่าง: ชีทหน้า 26 เขียน 10–50 เท่า เป็นข้อมูลเก่าที่สูงเกินจริง ห้ามใช้ตอบ · อัณฑะในช่องท้องอาจเสี่ยงสูงกว่าค่าเฉลี่ยนี้",
 mnemonic="<b>'ไม่ลง 4–6 · ผ่าแล้ว 2–3'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025 — Epidemiology and risk factors; AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes",
 variants=["ชาย 18 ปีอัณฑะขวาอยู่ในช่องท้อง อัณฑะซ้ายปกติ → laparoscopic orchiectomy ข้างขวา",
  "ชาย 30 ปีเคยมีอัณฑะไม่ลงถุงและผ่าแล้ว มีก้อนแข็งในอัณฑะข้างนั้น → ชนิดที่พบบ่อยที่สุดคือ seminoma",
  "เด็กชาย 8 เดือนอัณฑะไม่ลงถุงข้างเดียว คลำได้ที่ขาหนีบ → orchiopexy ไม่ต้องทำ ultrasound ก่อน"])
save(Q, OUT)

mk(Q, 140, [70],
 stem="A 32-year-old man had a left radical orchiectomy for seminoma. His right testis measures 9 mL, and he had cryptorchidism as a child. Which finding most strongly predicts a new invasive germ cell tumor in his right testis?",
 opts=["Isolated testicular microlithiasis on scrotal ultrasound",
       "A simple cyst in the head of the epididymis",
       "A small reactive hydrocele around the testis",
       "A father previously treated for testicular cancer",
       "Germ cell neoplasia in situ on biopsy"],
 interp="ชายเคยตัดอัณฑะซ้ายจาก seminoma อัณฑะขวาเล็ก (9 mL) และเคยเป็น cryptorchidism → เสี่ยงมะเร็งข้างที่เหลือ ถามสิ่งที่ทำนาย invasive GCT แรงที่สุด = <b>GCNIS</b> (รอยโรคตั้งต้น)",
 why="<b>GCNIS</b> (germ cell neoplasia in situ เดิมเรียก intratubular germ cell neoplasia) คือ<b>รอยโรคตั้งต้นของ germ cell tumor แทบทุกชนิด</b>ในผู้ใหญ่ (ยกเว้น spermatocytic tumor) ถ้าไม่รักษา<b>ราว 50% กลายเป็น invasive ใน 5 ปี</b> · ผู้ที่เคยเป็นมะเร็งอัณฑะข้างหนึ่ง อีกข้างพบ GCNIS ได้ถึงราว 9% · EAU ให้เสนอ <b>biopsy อัณฑะข้างที่เหลือ</b>ในกลุ่มเสี่ยงสูง: ปริมาตร &lt;12 mL, เคยเป็น cryptorchidism, อายุ &lt;40 ปี (ผู้ป่วยในโจทย์ครบ) · พบ GCNIS → <b>radiotherapy 18–20 Gy</b> (เป็นหมัน อาจลดการสร้าง testosterone), orchiectomy หรือ surveillance ถ้ายังต้องการมีบุตร · ปัจจัยอื่น เช่น microlithiasis หรือประวัติครอบครัวเป็นเพียงตัวบ่งชี้ทางอ้อม · สไลด์หน้า 70 ไฮไลต์ <b>\"Intratubular germ cell neoplasia\"</b>",
 wrong={
  "A":"<b>Microlithiasis</b> พบได้ราว 2–5% ของชายทั่วไป เดี่ยว ๆ เสี่ยงต่ำ EAU ไม่แนะนำ biopsy หรือ ultrasound ติดตามถ้าไม่มีปัจจัยเสี่ยงร่วม · ไม่มีสถานการณ์ใดที่ microlithiasis ทำนายมะเร็งแรงกว่าการพบ GCNIS เพราะ GCNIS คือรอยโรคตั้งต้นเอง",
  "B":"ถุงน้ำที่หัว epididymis อยู่นอกเนื้ออัณฑะ คลำแยกได้ ส่องไฟผ่าน เป็นโรคไม่ร้ายที่ไม่เพิ่มความเสี่ยงมะเร็ง · ไม่มีสถานการณ์ใดที่ epididymal cyst ทำนายมะเร็งแรงกว่า GCNIS เพราะไม่ได้เกิดจาก germ cell ในท่อสร้างอสุจิ",
  "C":"Reactive hydrocele อาจพบร่วมกับเนื้องอกและบังการคลำก้อน จึงต้อง ultrasound เนื้ออัณฑะเสมอ แต่เป็นผลตามมา ไม่ใช่รอยโรคตั้งต้น · ไม่มีสถานการณ์ใดที่ hydrocele ทำนายมะเร็งแรงกว่า GCNIS เพราะเป็นเพียงน้ำใน tunica vaginalis",
  "D":"พ่อเป็นมะเร็งอัณฑะเพิ่มความเสี่ยงราว 4 เท่า (พี่น้องชายราว 8 เท่า) เป็นปัจจัยเสี่ยงจริงบนสไลด์ แต่เป็นความเสี่ยงระดับประชากร · ไม่มีสถานการณ์ใดที่ประวัติครอบครัวทำนายแรงกว่า GCNIS ที่ราวครึ่งหนึ่งลุกลามใน 5 ปี"},
 trap="ผู้ป่วยมีปัจจัยเสี่ยงหลายอย่างจนเลือกตามความคุ้นเคย เช่น microlithiasis ที่เห็นบ่อยใน ultrasound — ตัวแยกคือ <b>รอยโรคตั้งต้น vs ตัวบ่งชี้ทางอ้อม</b>: GCNIS คือเซลล์มะเร็งในท่อที่รอเวลาลุกลาม",
 summary=["<b>GCNIS = รอยโรคตั้งต้นของ germ cell tumor ผู้ใหญ่ → invasive ราว 50% ใน 5 ปี</b>",
  "เดิมเรียก intratubular germ cell neoplasia · ไม่ใช่ต้นกำเนิดของ spermatocytic tumor",
  "เคยเป็นมะเร็งอัณฑะข้างหนึ่ง → อีกข้างพบ GCNIS ได้ถึงราว 9%",
  "เสนอ biopsy อีกข้าง: ปริมาตร &lt;12 mL · เคยเป็น cryptorchidism · อายุ &lt;40 ปี",
  "พบ GCNIS → RT 18–20 Gy · orchiectomy · หรือ surveillance ถ้าต้องการมีบุตร",
  "Microlithiasis เดี่ยว ๆ เสี่ยงต่ำ ไม่ต้อง biopsy ถ้าไม่มีปัจจัยเสี่ยงร่วม",
  "สไลด์หน้า 70 ปัจจัยเสี่ยง: Cryptorchidism · White race · Self and family history of testicular cancer · Intratubular germ cell neoplasia"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 70 ไฮไลต์ 'Intratubular germ cell neoplasia' ตรงกับ EAU Testicular Cancer 2025 ที่ใช้ชื่อปัจจุบันว่า GCNIS และให้เสนอ biopsy อีกข้างในกลุ่มเสี่ยงสูง · สไลด์ไม่ได้บอกอัตราลุกลามหรือการรักษา จึงอ้างจาก guideline",
 mnemonic="<b>'GCNIS = มะเร็งรอคิว — ครึ่งหนึ่งลุกลามใน 5 ปี'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025 — GCNIS and contralateral biopsy; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชาย 35 ปีหลังตัดอัณฑะข้างหนึ่งจากมะเร็ง biopsy อีกข้างพบ GCNIS อยากคงฮอร์โมนเพศชาย → RT 18–20 Gy แทนการตัดอัณฑะ",
  "ชาย 28 ปีหลังตัดอัณฑะจากมะเร็ง ต้องการมีบุตร biopsy อีกข้างพบ GCNIS → เก็บอสุจิแช่แข็งก่อน แล้วค่อยรักษา",
  "ชาย 45 ปีหลังตัดอัณฑะจาก seminoma อีกข้าง 18 mL ไม่เคยเป็น cryptorchidism → ไม่ต้อง biopsy สอนตรวจตนเอง",
  "ชาย 60 ปีก้อนอัณฑะเป็น spermatocytic tumor → ไม่พบ GCNIS ร่วมและพยากรณ์ดีมาก"])
upd(137, wrong={"A":"มองแบบ solid tumor ทั่วไปที่ stage IV = ประคับประคอง — ใช้ไม่ได้กับ germ cell tumor ที่แม้กระจายก็หายขาดได้ส่วนใหญ่ · จะถูกถ้าชาย 28 ปี GCT กลับเป็นซ้ำหลังทั้ง cisplatin และ high-dose chemotherapy และผ่าตัดไม่ได้"})
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (rv5) — รันซ้ำได้ =====
def _rp(n, f, old, new, k=None):
    q = Q[str(n)]
    if k is None:
        assert old in q[f], (n, f, old[:30]); q[f] = q[f].replace(old, new)
    else:
        assert old in q[f][k], (n, f, k, old[:30]); q[f][k] = q[f][k].replace(old, new)
_rp(132, 'interp', "ตัดลำไส้ส่วนสั้น", "แยกลำไส้ 1 ส่วน")
Q['133']['wrong']['E'] = "Augmentation ileocystoplasty เย็บลำไส้<b>เสริม</b>กระเพาะปัสสาวะเดิม ไม่ได้ตัดออก จึงใช้กับมะเร็งไม่ได้ · จะถูกถ้าชาย 35 ปีกระเพาะปัสสาวะหดเล็กจากวัณโรคที่รักษาครบแล้ว ไตและ urethra ปกติ ต้องตัดส่วนเหนือ trigone แล้วเสริมด้วยลำไส้"
Q['138']['wrong']['E'] = "ตัวเลขระดับนี้มาจากข้อมูลเก่าที่ประเมินเกินจริง · ไม่มีสถานการณ์ใดที่ cryptorchidism ล้วน (ไม่มี GCNIS หรือ DSD ร่วม) หลัง orchiopexy เสี่ยงถึงราว 50 เท่า เพราะแม้ไม่ผ่าตัดเลยก็ยังราว 4–6 เท่า"
Q['140']['wrong']['A'] = "<b>Microlithiasis</b> พบราว 2–5% ของชายทั่วไป เดี่ยว ๆ เสี่ยงต่ำ EAU ไม่แนะนำ biopsy ถ้าไม่มีปัจจัยเสี่ยงร่วม · จะถูกถ้าชาย 30 ปีหลังตัดอัณฑะข้างหนึ่งจากมะเร็ง ไม่ได้ biopsy อีกข้าง US พบ microlithiasis ร่วมกับ epididymal cyst"
Q['140']['wrong']['D'] = "พ่อเป็นมะเร็งอัณฑะเพิ่มความเสี่ยงราว 4 เท่า (พี่น้องชายราว 8 เท่า) เป็นปัจจัยเสี่ยงบนสไลด์แต่อ่อนกว่า GCNIS · จะถูกถ้าชาย 30 ปีหลังตัดอัณฑะจาก seminoma อีกข้าง 18 mL ไม่ได้ biopsy พบเพียง hydrocele เล็ก และพ่อเคยเป็นมะเร็งอัณฑะ"
save(Q, OUT)
