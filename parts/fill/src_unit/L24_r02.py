import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r02.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 11, [8, 9],
 stem="A 62-year-old man undergoes contrast-enhanced CT for epigastric pain. An incidental 3-cm cystic mass in the left kidney has a smooth, minimally thickened 3-mm enhancing wall with no nodules, and the radiologist reports it as Bosniak IIF. He is otherwise healthy with normal renal function. Which follow-up plan is most appropriate for this lesion?",
 opts=["No imaging follow-up, as the lesion is benign",
       "Imaging every one to two years for life",
       "Partial nephrectomy now, as most such masses are malignant",
       "Repeat imaging after antibiotics to confirm resolution",
       "Imaging at 6 and 12 months, then yearly to 5 years"],
 interp="ก้อนซีสต์ไตผนังหนาขึ้นเล็กน้อย 3 mm enhance ไม่มี nodule = <b>Bosniak IIF</b> ในคนทั่วไปที่ไม่มี RCC syndrome → ถามตารางติดตามด้วย imaging ต้องใช้หลักว่า IIF ส่วนใหญ่ benign แต่ต้องดูว่า morphology เปลี่ยนไปเป็น III/IV หรือไม่",
 why="ตัว <b>F</b> ใน IIF คือ <b>Follow-up</b> — Bosniak 2019 จัดเข้า IIF เมื่อผนังหรือ septa หนาขึ้นเรียบ ๆ <b>3 mm</b> และ enhance หรือมี septa บางเรียบ <b>≥4 เส้น</b> · ก้อนกลุ่มนี้<b>ส่วนใหญ่ benign</b> (มะเร็งราว 5–10%) และถ้าเป็นมะเร็งก็แทบทั้งหมด <b>indolent</b> จึงไม่ผ่าตัดทันที แต่ก็ไม่ปล่อยเหมือน I/II เพราะยังมีส่วนน้อยที่ค่อย ๆ หนาขึ้นจนเป็น III/IV · ตารางมาตรฐานคือ <b>imaging ที่ 6 และ 12 เดือน แล้วปีละครั้งจนครบ 5 ปี</b> ด้วย CT หรือ MRI แบบ renal mass protocol · สิ่งที่ดูคือ <b>morphologic change</b> — ผนัง/septa หนา ≥4 mm หรือผิวขรุขระ (→ III) หรือมี enhancing nodule (→ IV) จึงเปลี่ยนแผนเป็นปรึกษา urology · ขนาดโตขึ้นอย่างเดียวไม่ใช่เกณฑ์ upgrade · ครบ 5 ปีไม่เปลี่ยน = เลิกติดตาม · สไลด์หน้า 8 ลายมือที่ปลายวงเล็บตรง IIF <b>\"follow up\"</b> และหน้า 9 <b>\"Generally, Bosniak IIF masses are followed by imaging at 6 months and 12 months, then annually for a total of 5 years\"</b>",
 wrong={
  "A":"ไม่ต้องติดตามเป็นคำแนะนำของ Bosniak I และ II ที่จัดว่า benign จริง — IIF ยังมีโอกาสเปลี่ยน morphology ได้ จึงต้องติดตาม 5 ปี · จะถูกถ้าผู้ป่วยมีซีสต์ไต 3 cm ผนังเรียบบาง ≤2 mm มี septa บางเรียบ 2 เส้นที่ enhance เล็กน้อย ไม่มี nodule (Bosniak II) ซึ่งรายงานว่า benign ไม่ต้องติดตาม",
  "B":"ตรวจภาพทุก 1–2 ปีตลอดชีวิตเป็นแนวทางของผู้มี hereditary RCC syndrome ที่ก้อนเกิดใหม่ได้ตลอด ไม่ใช่ IIF ในคนทั่วไปซึ่งหยุดติดตามเมื่อครบ 5 ปี · จะถูกถ้าชายอายุ 25 ปีที่เป็น von Hippel–Lindau (เคยผ่าตัด cerebellar hemangioblastoma) และมีซีสต์ไตสองข้าง ต้องทำ MRI ช่องท้องเป็นระยะตลอดชีวิต",
  "C":"ผ่าตัดเพราะส่วนใหญ่เป็นมะเร็งคือหลักของ Bosniak IV (มะเร็งราว 75–90%) — IIF ส่วนใหญ่ benign การผ่าตัดทันทีจึงเป็น overtreatment · จะถูกถ้าผู้ป่วยแข็งแรงอายุ 55 ปีมีซีสต์ไตส่วนล่าง 3 cm ที่มี enhancing nodule 8 mm ขอบป้านยื่นจากผนัง ไตอีกข้างปกติ ไม่มีการแพร่กระจาย",
  "D":"ตรวจซ้ำหลังให้ยาปฏิชีวนะใช้กับรอยโรคอักเสบ เช่น infected cyst หรือ renal abscess ที่อาจหน้าตาเหมือนซีสต์ผนังหนา — ผู้ป่วยในโจทย์ไม่มีไข้หรือหลักฐานติดเชื้อ · จะถูกถ้าหญิงเบาหวานมีไข้ ปวดสีข้าง ปัสสาวะมีเม็ดเลือดขาว และ CT พบก้อนน้ำผนังหนาในไต ให้ยาปฏิชีวนะแล้วต้องตรวจภาพซ้ำยืนยันว่าก้อนยุบ"},
 trap="เห็น enhancing wall แล้วตกใจจนเลือกผ่าตัด หรือเห็น 'ส่วนใหญ่ benign' แล้วปล่อยเหมือน II — IIF อยู่ตรงกลาง: ผนัง 3 mm (ยังไม่ถึง 4 mm ของ III) ไม่มี nodule (ยังไม่ใช่ IV) จึงติดตาม 6, 12 เดือนแล้วรายปีถึง 5 ปี",
 summary=["Bosniak IIF = ติดตาม imaging ที่ 6 และ 12 เดือน แล้วปีละครั้งรวม 5 ปี (F = Follow-up)",
  "เกณฑ์ IIF: ผนังหรือ septa หนาเรียบ 3 mm และ enhance · หรือ septa บางเรียบ ≥4 เส้น · ไม่มี nodule",
  "IIF ส่วนใหญ่ benign (มะเร็งราว 5–10%) ถ้าเป็นมะเร็งเกือบทั้งหมด indolent",
  "ระหว่างติดตามดู morphology: หนา ≥4 mm หรือขรุขระ → III · มี enhancing nodule → IV → ปรึกษา urology · โตอย่างเดียวไม่ upgrade",
  "Bosniak I/II = benign ไม่ต้องติดตาม · III ~50% มะเร็ง · IV ส่วนใหญ่มะเร็ง",
  "ตาราง Bosniak ไม่ใช้กับผู้มี RCC syndrome (VHL ฯลฯ) ซึ่งติดตามตลอดชีวิตตามแนวทางเฉพาะ",
  "สไลด์หน้า 8 ลายมือ: I–II \"benign\" · IIF \"follow up\" · III–IV \"treat เหมือน CA\""],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงตามประโยคใน Table 4 ของ Bosniak 2019 บนสไลด์หน้า 9 และลายมือหน้า 8 ที่เขียน follow up ที่ IIF · EAU Guidelines RCC 2025 ก็ให้ติดตาม IIF ด้วย imaging ถึง 5 ปี · สไลด์ไม่ได้ระบุ modality ในทางปฏิบัติใช้ modality เดิมเพื่อเทียบกันได้ หรือ MRI เพื่อลดรังสีในคนอายุน้อย",
 mnemonic="<b>'IIF = I Follow 6-12 แล้วรายปีถึง 5'</b>",
 guide="Silverman SG, et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["ซีสต์ IIF ที่ติดตามครบ 12 เดือนแล้วพบ septum หนาขึ้นเป็น 5 mm และ enhance → upgrade เป็น Bosniak III ส่งปรึกษา urology",
  "ซีสต์ IIF ที่ติดตามครบ 5 ปีโดย morphology ไม่เปลี่ยน แม้ขนาดโตขึ้น 4 mm → เลิกติดตามได้",
  "ผู้ป่วยที่ติดตาม IIF แล้ว CT ครั้งถัดไปพบ enhancing nodule 6 mm ขอบป้านยื่นจากผนัง → Bosniak IV ส่งผ่าตัด",
  "MRI พบก้อนซีสต์ไตที่ heterogeneously hyperintense บน unenhanced fat-saturated T1 โดยไม่มี nodule → Bosniak IIF แบบ MRI ติดตามตามตารางเดียวกัน"])
save(Q, OUT)

mk(Q, 12, [8, 9],
 stem="A 54-year-old woman with no comorbidities has a 4-cm cystic mass in the right kidney found on CT for gallstones. The mass has a smooth thin outer wall and two septa, one of which is irregular, measures 5 mm in thickness, and enhances after contrast; no discrete nodule is present. She has no family history of renal tumors. What is the most appropriate next step?",
 opts=["Reassure and discharge without further imaging",
       "Ultrasound-guided aspiration of the cyst fluid",
       "Urology referral for management as localized RCC",
       "Repeat CT at 6 and 12 months, then yearly for 5 years",
       "Percutaneous ethanol sclerotherapy of the cystic mass"],
 interp="ซีสต์ไตมี septum หนา 5 mm ขรุขระ enhance แต่ไม่มี nodule = <b>Bosniak III</b> ในหญิงแข็งแรง → ถามขั้นต่อไป ต้องใช้หลักว่า III มีโอกาสมะเร็งราวครึ่งหนึ่ง จึงต้องเข้าสู่การดูแลแบบก้อนมะเร็งไต ไม่ใช่ติดตามแบบ IIF",
 why="Bosniak 2019 จัด <b>III</b> เมื่อผนังหรือ septa <b>หนา ≥4 mm</b> หรือ<b>ขรุขระ</b> (มีปุ่มนูนขอบป้าน ≤3 mm) และ <b>enhance</b> แต่ยังไม่มี nodule (ถ้ามี nodule ≥4 mm ขอบป้าน หรือปุ่มขอบแหลมขนาดใดก็ได้ = IV) · โอกาสเป็นมะเร็ง<b>ราว 50%</b> (intermediate probability) ส่วนที่เป็นมะเร็งมักเป็น clear cell RCC เกรดต่ำหรือ multilocular cystic renal neoplasm ที่พยากรณ์โรคดี · รายงานมาตรฐานจึงเขียนให้<b>ปรึกษา urology</b> และหลักเดิมคือ<b>ดูแลเหมือน localized RCC</b> — ผู้ป่วยแข็งแรงก้อน 4 cm ส่วนใหญ่ได้ <b>partial nephrectomy</b> (ระวังไม่ให้ซีสต์แตกในแผล) · EAU 2025 ให้ <b>active surveillance</b> เป็นทางเลือกร่วมตัดสินใจได้ใน III เพราะมะเร็งในกลุ่มนี้มักโตช้า ซึ่งต้องตัดสินโดย urologist ไม่ใช่ปล่อยกลับ · ไม่เจาะดูดหรือฉีด sclerosant เพราะ cytology ไวต่ำและเสี่ยงทำให้เซลล์มะเร็งหกกระจาย · สไลด์หน้า 8 ลายมือคร่อม III–IV <b>\"treat เหมือน CA\"</b> และหน้า 9 ลายมือใต้ Bosniak III <b>\"50:50\"</b>",
 wrong={
  "A":"ปล่อยกลับไม่ตรวจต่อเป็นแนวทางของ Bosniak I ที่เป็น simple cyst ความเสี่ยงมะเร็งแทบ 0% — septum หนาขรุขระที่ enhance คือเนื้อเยื่อมีชีวิตที่อาจเป็นมะเร็ง · จะถูกถ้าหญิงอายุ 54 ปีมีซีสต์ไต 4 cm ผนังบางเรียบ ไม่มี septa ไม่มี calcification ความทึบ 5 HU ไม่ enhance",
  "B":"เจาะดูดด้วย ultrasound ใช้ระบายของเหลวจากซีสต์ที่ก่ออาการหรือติดเชื้อ ไม่ใช่วิธีวินิจฉัยมะเร็งในซีสต์ซับซ้อน เพราะ cytology ของน้ำซีสต์ไวต่ำ · จะถูกถ้าผู้ป่วยมีไข้สูง ปวดสีข้าง ซีสต์ไต 6 cm เดิมมีผนังหนาขึ้นพร้อม debris และไม่ดีขึ้นหลังให้ยาปฏิชีวนะ 72 ชั่วโมง (infected cyst) ต้องระบายหนอง",
  "D":"CT ที่ 6, 12 เดือนแล้วรายปีถึง 5 ปีคือตารางของ Bosniak IIF ที่ส่วนใหญ่ benign — III เสี่ยงมะเร็งราวครึ่งหนึ่ง การติดตามเองโดยไม่ปรึกษา urology จึงไม่พอ · จะถูกถ้าผู้ป่วยมีซีสต์ไต 4 cm ที่มี septa บางเรียบ ≤2 mm จำนวน 5 เส้น enhance ไม่มีส่วนหนาหรือ nodule",
  "E":"Ethanol sclerotherapy ใช้ทำลายเยื่อบุซีสต์ benign ที่ก่ออาการ เพื่อลดการกลับมาเป็นซ้ำหลังเจาะดูด — ห้ามใช้กับซีสต์ที่อาจเป็นมะเร็ง · จะถูกถ้าผู้ป่วยมี simple cyst 8 cm ปวดสีข้าง เจาะดูดแล้วอาการหายแต่ซีสต์กลับมา ฉีดสีแล้วไม่ต่อกับ collecting system และไม่อยากผ่าตัด"},
 trap="สับสน IIF กับ III จนเลือกติดตามด้วย imaging — ตัวแยกคือ<b>ความหนา</b>: 3 mm = IIF · ≥4 mm หรือขรุขระ = III · septum 5 mm ขรุขระ enhance ต้องส่ง urology แม้ยังไม่มี nodule",
 summary=["Bosniak III = ผนังหรือ septa หนา ≥4 mm หรือขรุขระ และ enhance · ไม่มี nodule → มะเร็งราว 50% → ปรึกษา urology ดูแลเหมือน localized RCC",
  "ผู้ป่วยแข็งแรง: ผ่าตัด เน้น partial nephrectomy เมื่อทำได้ ระวังซีสต์แตกกระจาย",
  "EAU 2025: III ดูแลแบบ localized RCC หรือเสนอ active surveillance (weak) · IV ดูแลแบบ localized RCC (strong)",
  "มะเร็งที่เกิดใน III มักเกรดต่ำ โตช้า พยากรณ์โรคดีกว่า solid RCC ขนาดเท่ากัน",
  "ไม่เจาะดูดหรือ biopsy ซีสต์ซับซ้อน ยกเว้นมี solid component ชัด (EAU)",
  "ไล่ความหนา: ≤2 mm (I–II) → 3 mm (IIF) → ≥4 mm (III) → nodule (IV)",
  "สไลด์หน้า 9 ลายมือ \"50:50\" ที่ Bosniak III"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — septum หนา 5 mm ขรุขระ enhance ตรงเกณฑ์ III บนสไลด์หน้า 8 และลายมือ \"treat เหมือน CA\" กับ \"50:50\" · สไลด์ยังสอนแบบ III–IV ผ่าตัดทุกราย ส่วน EAU Guidelines RCC 2025 เพิ่ม active surveillance เป็นทางเลือก (weak) สำหรับ III หลังคุยกับผู้ป่วย ซึ่งก็ยังเริ่มจากการส่งปรึกษา urology เหมือนคำตอบ",
 mnemonic="<b>'III = ครึ่งต่อครึ่ง ส่งหมอไต (uro)' · 3 mm Follow · 4 mm ส่ง uro</b>",
 guide="Silverman SG, et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["ชายอายุ 86 ปี หัวใจล้มเหลวรุนแรง มีซีสต์ไต Bosniak III 2.5 cm → active surveillance หลังคุยกับผู้ป่วย แทนการผ่าตัด",
  "ระหว่าง laparoscopic partial nephrectomy ของ Bosniak III ซีสต์แตกน้ำหกในช่องท้อง → ดูดและล้างให้หมด รายงานไว้เพราะเสี่ยง peritoneal seeding ถ้าเป็นมะเร็ง",
  "MRI พบซีสต์ไตมีผนังขรุขระเป็นปุ่มนูนขอบป้านสูง 2 mm ที่ enhance → Bosniak III แม้ผนังส่วนอื่นบาง",
  "ซีสต์ไต septum หนา 5 mm แต่ไม่ enhance ทั้ง CT และ MRI → ไม่เข้าเกณฑ์ III เพราะเกณฑ์ต้อง enhancing"])

mk(Q, 13, [8, 9],
 stem="A 47-year-old man undergoes noncontrast CT for left renal colic, which confirms a 4-mm distal ureteric stone. An incidental 1.5-cm well-defined, homogeneous lesion in the right kidney measures 78 HU and has a thin smooth wall without septa, calcification, or nodularity. He has normal renal function. What is the most appropriate management of the right renal lesion?",
 opts=["Renal mass protocol CT to assess for enhancement",
       "Percutaneous core biopsy of the lesion",
       "Imaging at 6 and 12 months, then yearly for 5 years",
       "No further imaging or follow-up",
       "Laparoscopic partial nephrectomy"],
 interp="CT ไม่ฉีดสีพบก้อนไตเนื้อเดียวกัน ผนังบางเรียบ ความทึบ <b>78 HU (≥70)</b> = Bosniak II ชนิด hyperattenuating (hemorrhagic/ proteinaceous cyst) → ถามว่าต้องทำอะไรต่อ ต้องใช้หลักว่า Bosniak II เป็น benign ไม่ต้องติดตาม",
 why="Bosniak 2019 ขยาย class <b>II</b> ให้รวมก้อนที่บอกได้จาก CT ครั้งเดียวว่า benign โดยไม่ต้องฉีดสีเพิ่ม หนึ่งในนั้นคือก้อนที่<b>เนื้อเดียวกันและ ≥70 HU บน CT ไม่ฉีดสี</b> — คือ<b>ซีสต์ที่มีเลือดหรือโปรตีนสูง</b> (hemorrhagic/ proteinaceous cyst) เพราะ RCC แทบไม่มีความทึบถึง 70 HU แบบสม่ำเสมอก่อนฉีดสี · กลุ่ม II อื่นได้แก่ septa บาง 1–3 เส้น · ก้อน −9 ถึง 20 HU บน CT ไม่ฉีดสี · ก้อน 21–30 HU ใน portal venous phase · ก้อนความทึบต่ำที่เล็กเกินจะวัด · ทุกชนิดต้องผนังบางเรียบ ≤2 mm · การจัดการคือ<b>ไม่ต้องตรวจเพิ่มหรือติดตาม</b> รายงานใช้คำว่า benign หรือ likely benign Bosniak II (กรณียังพิสูจน์ไม่ได้ว่าเป็นซีสต์) · ข้อควรระวัง: ถ้าทึบ <b>21–69 HU</b> บน CT ไม่ฉีดสี = indeterminate ต้องทำ renal mass protocol CT หรือ MRI ต่อ · สไลด์หน้า 8 ตาราง II ชนิดที่ 2 <b>\"Homogeneous hyperattenuating (≥ 70 HU) masses at noncontrast CT\"</b> ลายมือ <b>\"benign\"</b> และหน้า 9 Bosniak II <b>\"requiring no follow-up\"</b>",
 wrong={
  "A":"Renal mass protocol CT (ก่อนและหลังฉีดสี) ใช้ตัดสินก้อนที่ไม่ฉีดสีแล้วยังบอกไม่ได้ว่าเป็นน้ำหรือเนื้อ — ก้อนที่ทึบ ≥70 HU เนื้อเดียวกันจัดเป็น II ได้เลย · จะถูกถ้าชายอายุ 47 ปีที่ CT ไม่ฉีดสีพบก้อนไต 1.5 cm เนื้อเดียวกันทึบ 40 HU (ช่วง 21–69 HU แยกซีสต์โปรตีนสูงกับ solid RCC ไม่ได้)",
  "B":"Core biopsy ใช้กับ solid renal mass ที่ผลจะเปลี่ยนการรักษา เช่นก่อน ablation หรือ active surveillance — ก้อน benign ไม่ต้องเจาะ และ EAU ไม่ให้ biopsy ก้อนซีสต์ที่ไม่มี solid ชัด · จะถูกถ้าชายอายุ 78 ปีโรคร่วมมาก มี solid enhancing mass 2.5 cm และวางแผน thermal ablation",
  "C":"ติดตาม 6, 12 เดือนแล้วรายปีถึง 5 ปีคือตาราง Bosniak IIF — ก้อนในโจทย์ผนังบาง ≤2 mm ไม่มี septa จึงไม่ใช่ IIF · จะถูกถ้าผู้ป่วยมีซีสต์ไตที่ septa บางเรียบ 6 เส้นและ enhance ไม่มีส่วนหนา ≥4 mm หรือ nodule",
  "E":"Partial nephrectomy เป็นมาตรฐานของ cT1a RCC หรือ Bosniak IV ในผู้ป่วยที่ผ่าตัดได้ — ไม่ทำกับซีสต์ benign · จะถูกถ้าชายอายุ 47 ปีมีก้อน solid ไตขวา 3 cm ที่ enhance ชัดจาก 30 เป็น 110 HU บน renal mass protocol CT ไม่มีไขมันในก้อน"},
 trap="เห็นก้อนทึบสูง (78 HU) แล้วคิดว่าเป็นเนื้อแข็งจึงสั่ง CT ฉีดสีหรือผ่าตัด — ความทึบสูงสม่ำเสมอ<b>ก่อนฉีดสี</b>คือเลือด/โปรตีนในซีสต์ ไม่ใช่เนื้องอก · ช่วงที่น่ากังวลคือ 21–69 HU บน CT ไม่ฉีดสี ไม่ใช่ ≥70",
 summary=["Bosniak II = benign ไม่ต้องติดตาม รวมถึงก้อนเนื้อเดียวกัน ≥70 HU บน CT ไม่ฉีดสี (hemorrhagic/ proteinaceous cyst)",
  "II แบบอื่น: septa บาง 1–3 เส้น · −9 ถึง 20 HU ไม่ฉีดสี · 21–30 HU ใน portal venous phase · ก้อนเล็กเกินวัด — ผนัง ≤2 mm ทุกชนิด",
  "ไม่ฉีดสี 21–69 HU เนื้อเดียวกัน = indeterminate → renal mass protocol CT หรือ MRI",
  "Enhancement ที่มีความหมาย: เพิ่ม ≥20 HU = enhance · 10–19 HU = equivocal",
  "รายงาน II: \"Benign Bosniak II renal cyst\" หรือ \"Likely benign … requiring no follow-up\"",
  "Bosniak I/II เพิ่ม CT ซ้ำ = รังสีและค่าใช้จ่ายโดยไม่มีประโยชน์"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ก้อนครบเกณฑ์ Bosniak II ชนิด hyperattenuating ≥70 HU ตามตารางสไลด์หน้า 8 และ Table 4 หน้า 9 ที่ไฮไลต์ no follow-up · ตาราง 2019 นี้ตรงกับแนวปฏิบัติปัจจุบัน (ACR และ EAU Guidelines RCC 2025 อ้างอิง Bosniak 2019) ไม่มีจุดขัด · ข้อจำกัดเดียวคือใช้ได้เมื่อก้อนเนื้อเดียวกันจริงและวัดได้ชัด",
 mnemonic="<b>'70 ขึ้นไปไม่ฉีดสี = เลือดในซีสต์ ไม่ต้องตามหา'</b>",
 guide="Silverman SG, et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); ACR Incidental Findings Committee white paper on renal masses (J Am Coll Radiol 2018); EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["CT portal venous phase พบก้อนไต 2 cm เนื้อเดียวกัน 25 HU ผนังบาง → Bosniak II ไม่ต้องติดตาม",
  "ก้อนไต 8 mm ความทึบต่ำ เล็กเกินกว่าจะวัด HU ได้ในผู้ป่วยทั่วไป → Bosniak II (too small to characterize) ไม่ต้องติดตาม",
  "MRI พบก้อนไตเนื้อเดียวกันสว่างมากบน T1 ราว 2.5 เท่าของเนื้อไต ไม่มี septa → Bosniak II ชนิด MRI (hemorrhagic cyst)",
  "ผู้ป่วยมีก้อนไตเนื้อเดียวกัน 15 HU บน CT ไม่ฉีดสีและ 18 HU หลังฉีดสี → enhance น้อยกว่า 10 HU = ซีสต์ ไม่ต้องติดตาม"])
save(Q, OUT)

mk(Q, 14, [10],
 stem="A 66-year-old man has abdominal ultrasound during a routine health check. The right kidney contains a 3-cm round, anechoic lesion with a smooth, imperceptibly thin wall and posterior acoustic enhancement; there are no septa, calcifications, solid components, or internal Doppler flow. He is asymptomatic, and his serum creatinine and urinalysis are normal. What is the most appropriate next step?",
 opts=["Contrast-enhanced CT with a renal mass protocol",
       "Laparoscopic unroofing of the cyst",
       "Reassurance with no further imaging",
       "Urine cytology and flexible cystoscopy",
       "Genetic testing for polycystic kidney disease"],
 interp="US พบก้อนกลม <b>anechoic</b> ขอบเรียบคม ผนังบาง posterior acoustic enhancement ไม่มี septa/calcification/solid/flow ในชายสูงอายุไม่มีอาการ = <b>simple renal cyst</b> → ถามขั้นต่อไป · หลัก: simple cyst เสี่ยงมะเร็ง ~0% ไม่ต้องตรวจเพิ่ม",
 why="Simple renal cyst พบบ่อยมากและเพิ่มตามอายุ (พบในคนอายุเกิน 50 ปีราวหนึ่งในสี่ถึงครึ่งหนึ่ง) · บน <b>ultrasound</b> ถ้าครบ 4 ข้อ — <b>anechoic</b> · <b>ขอบเรียบคม ผนังบาง</b> · <b>posterior acoustic enhancement</b> · ไม่มี septa หนา calcification ส่วน solid หรือ flow — ถือว่าวินิจฉัยได้แล้วโดยไม่ต้องจัด Bosniak ด้วย CT เพราะเป็นภาพเดียวกับ <b>Bosniak I</b> ซึ่ง<b>ความเสี่ยงมะเร็งราว 0%</b> · จึง<b>ไม่ต้อง CT ไม่ต้องติดตาม ไม่ต้องรักษา</b> ถ้าไม่มีอาการ ควรอธิบายให้ผู้ป่วยสบายใจ · US ต้องส่งต่อ CT หรือ MRI renal mass protocol เมื่อมีลักษณะไม่ simple เช่น septa หนา ผนังหนา calcification ก้อนเนื้อ หรือ flow ใน septum · การรักษา cyst ทำเฉพาะเมื่อมีอาการจากก้อนใหญ่ (ปวด กด collecting system) · สไลด์หน้า 10 <b>\"Hair-line thin wall, water attenuation, no septa &amp; calcification &amp; solid component\"</b> ลายมือบนภาพ USG <b>\"ใส ๆ, ก้อนไม่ใหญ่\"</b> และในซีสต์ <b>\"0% CA risk\"</b>",
 wrong={
  "A":"Renal mass protocol CT ใช้จัด Bosniak เมื่อ US เห็นลักษณะไม่ simple หรือก้อน indeterminate — simple cyst ชัดเจนบน US ไม่ต้องเพิ่มรังสีและสารทึบรังสี · จะถูกถ้าชายอายุ 66 ปีที่ US พบก้อนไต 3 cm มี septa หนาหลายเส้นและมี Doppler flow ใน septum",
  "B":"Laparoscopic unroofing เป็นการรักษาซีสต์ benign ขนาดใหญ่ที่ก่ออาการ ซึ่ง recurrence ต่ำสุด — ซีสต์ 3 cm ไม่มีอาการไม่ต้องรักษา · จะถูกถ้าหญิงอายุ 45 ปีมี simple cyst 10 cm ปวดสีข้างเรื้อรัง ตรวจไม่พบสาเหตุอื่น และเคยเจาะดูดแล้วอาการหายแต่กลับมาใหม่",
  "D":"Urine cytology และ cystoscopy คือการตรวจหาสาเหตุของ hematuria โดยเฉพาะ urothelial cancer — ผู้ป่วยในโจทย์ urinalysis ปกติไม่มีเลือดในปัสสาวะ · จะถูกถ้าชายอายุ 66 ปีสูบบุหรี่ 40 pack-years มาด้วยปัสสาวะเป็นเลือดสด ไม่ปวด CT urography ไม่พบก้อนในไตหรือท่อไต",
  "E":"Genetic testing ช่วยวินิจฉัย ADPKD เมื่อภาพตรวจกำกวม เช่นผู้บริจาคไตอายุน้อยที่มีประวัติครอบครัว — ซีสต์เดียวในผู้สูงอายุที่ไม่มีประวัติครอบครัวคือ simple cyst · จะถูกถ้าชายอายุ 25 ปีจะบริจาคไตให้พี่ชายที่ฟอกไตจาก ADPKD และ US พบซีสต์ไตเพียง 1 อัน"},
 trap="เห็นก้อนในไตแล้วคิดว่าต้องแยกมะเร็งด้วย CT ทุกราย — US ที่ครบเกณฑ์ simple cyst (anechoic ผนังบาง posterior enhancement ไม่มี septa/solid/flow) จบได้เลย · จะส่ง CT เมื่อมีลักษณะใดลักษณะหนึ่งไม่ simple เท่านั้น",
 summary=["Simple renal cyst บน US ครบเกณฑ์ = Bosniak I = มะเร็ง ~0% → ไม่ต้องตรวจเพิ่ม ไม่ต้องติดตาม ไม่ต้องรักษาถ้าไม่มีอาการ",
  "เกณฑ์ US: anechoic · ขอบเรียบคม ผนังบาง · posterior acoustic enhancement · ไม่มี septa หนา calcification solid หรือ flow",
  "บน CT: −9 ถึง 20 HU ผนัง ≤2 mm ไม่มี septa/calcification ผนังอาจ enhance ได้",
  "ส่งต่อ CT/MRI renal mass protocol เมื่อ US ไม่ simple: septa หนา ผนังหนา calcification ก้อนเนื้อ flow",
  "พบบ่อยตามอายุ (อายุ &gt;50 ปีพบราวหนึ่งในสี่ถึงครึ่งหนึ่ง) · รักษาเฉพาะเมื่อมีอาการ",
  "สไลด์หน้า 10 ลายมือ \"0% CA risk\" · \"ใส ๆ, ก้อนไม่ใหญ่\""],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ลักษณะ US ครบ simple cyst ตรงกับสไลด์หน้า 10 และลายมือ 0% CA risk · ACR white paper 2018 และ Bosniak 2019 ยอมรับว่าซีสต์ที่ US ยืนยันว่า simple ไม่ต้องตรวจต่อ · Bosniak จัดจาก CT/MRI ส่วนสไลด์ใช้ภาพ US และ CT ประกอบ Category I โดยไม่แยกเกณฑ์ US ซึ่งใช้ได้เมื่อภาพชัดและครบเกณฑ์",
 mnemonic="<b>'ดำ ใส บาง หลังสว่าง = Simple ไม่ต้องตามต่อ'</b>",
 guide="Herts BR, et al. Management of the Incidental Renal Mass on CT: A White Paper of the ACR Incidental Findings Committee (J Am Coll Radiol 2018;15:264–273); Silverman SG, et al. Bosniak Classification, Version 2019 (Radiology 2019); Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease",
 variants=["US พบซีสต์ไต 2 cm มี calcification หนาเป็นก้อนที่ผนังด้านหนึ่ง → ไม่ simple ส่ง CT renal mass protocol",
  "หญิงอายุ 30 ปี US ไตสองข้างโตมีซีสต์หลายสิบอัน มารดาฟอกไต → ADPKD ไม่ใช่ simple cyst ต้องดูแลความดันและการทำงานของไต",
  "US พบซีสต์ไต 12 cm ที่ขั้วล่างกด renal pelvis มี hydronephrosis และปวดสีข้าง → simple cyst ที่มีอาการ พิจารณารักษา",
  "ซีสต์ข้างกรวยไต (parapelvic cyst) ดูคล้าย hydronephrosis บน US → CT excretory phase แยกได้ว่าไม่ต่อกับ collecting system"])

mk(Q, 15, [10],
 stem="A 59-year-old woman has a 10-HU renal lesion with a hairline nonenhancing wall. What would aspiration most likely yield?",
 opts=["Turbid fluid rich in neutrophils",
       "Clear straw-colored transudate",
       "Old blood with hemosiderin-laden macrophages",
       "Urine with creatinine far above serum levels",
       "Bloody fluid containing malignant cells"],
 interp="ก้อนไต <b>10 HU</b> (ช่วงน้ำ −9 ถึง 20) ผนังบางเส้นผม ไม่ enhance = <b>simple cyst (Bosniak I)</b> → ถามว่าน้ำในซีสต์ควรมีลักษณะอย่างไร ต้องเชื่อมความทึบบน CT กับองค์ประกอบของของเหลว",
 why="ความทึบบน CT สะท้อนสิ่งที่อยู่ในก้อน: น้ำบริสุทธิ์ = 0 HU · <b>simple cyst</b> อยู่ช่วง <b>−9 ถึง 20 HU</b> เพราะเป็น<b>ของเหลวใสคล้าย transudate</b> สีเหลืองฟาง โปรตีนต่ำ เซลล์น้อย สร้างจากเยื่อบุ tubule ชั้นเดียว (เชื่อว่าเกิดจาก tubule อุดตันแล้วโป่งเป็นถุงที่แยกจาก nephron) · ถ้ามีเลือดหรือโปรตีนสูงความทึบจะขึ้นไป ≥70 HU (hemorrhagic/ proteinaceous cyst) · หนองหรือ debris ทำให้ทึบขึ้นและผนังหนา enhance · ปัสสาวะใน calyceal diverticulum ความทึบเท่าน้ำแต่จะ<b>เติมสารทึบรังสีใน excretory phase</b> · ก้อนในโจทย์ทั้ง 10 HU ผนังบางไม่ enhance = ซีสต์น้ำใส · ในทางปฏิบัติ simple cyst ที่ไม่มีอาการ<b>ไม่ต้องเจาะ</b> และถ้าเจาะ (เช่นเพื่อรักษาอาการ) น้ำใสเหลืองฟางก็ไม่ต้องส่ง cytology · สไลด์หน้า 10 <b>\"Transudate-like clear / straw-colored fluid\"</b>",
 wrong={
  "A":"น้ำขุ่นมี neutrophil คือหนองจาก infected cyst หรือ renal abscess ซึ่งบน CT ทึบกว่าน้ำ ผนังหนาและ enhance มักมีไข้ — ก้อนในโจทย์ 10 HU ผนังบางไม่ enhance · จะถูกถ้าหญิงเบาหวานมีไข้สูง ปวดสีข้าง CT พบก้อนน้ำในไตผนังหนา enhance มี stranding รอบไต แล้วเจาะระบาย",
  "C":"เลือดเก่ามี hemosiderin-laden macrophage คือ hemorrhagic cyst ซึ่งบน CT ไม่ฉีดสีเนื้อเดียวกันทึบ ≥70 HU (Bosniak II) — ไม่ใช่ 10 HU · จะถูกถ้าผู้ป่วยมีซีสต์ไตที่ CT ไม่ฉีดสีทึบ 80 HU เนื้อเดียวกันผนังบาง หลังปวดสีข้างเฉียบพลัน แล้วเจาะดูดเพื่อบรรเทาอาการ",
  "D":"ปัสสาวะที่ creatinine สูงกว่าเลือดหลายเท่าพบใน urinoma หรือ calyceal diverticulum ที่ต่อกับ collecting system — CT ช่วงแรกทึบเท่าน้ำแต่เติมสารทึบรังสีใน delayed phase · จะถูกถ้าผู้ป่วยหลัง blunt renal trauma มีก้อนน้ำรอบไตที่ excretory phase เห็นสารทึบรังสีรั่วเข้าไป แล้วเจาะส่งตรวจ",
  "E":"น้ำปนเลือดมีเซลล์มะเร็งคือ cystic RCC ที่มี septa หนาหรือ solid component enhance (Bosniak III–IV) — ไม่ใช่ซีสต์ผนังบางไม่ enhance และไม่ควรเจาะเพราะ cytology ไวต่ำ · จะถูกถ้าผู้ป่วยซีสต์ไตมี enhancing nodule 1.5 cm ที่ผ่าตัดแล้วน้ำในซีสต์ปนเลือดและ cytology พบ clear cell RCC"},
 trap="คิดว่าก้อนไตทุกก้อนอาจเป็นเลือดหรือมะเร็ง — ให้อ่าน HU ก่อน: −9 ถึง 20 HU + ผนังบางไม่ enhance = น้ำใส · ≥70 HU เนื้อเดียวกัน = เลือด/โปรตีน · มีส่วนหนาหรือ nodule ที่ enhance = นึกถึงมะเร็ง",
 summary=["Simple cyst (Bosniak I): ของเหลวใสคล้าย transudate สีเหลืองฟาง · CT −9 ถึง 20 HU · ผนังบางเส้นผม",
  "ไล่ HU ไม่ฉีดสี: −9 ถึง 20 = น้ำ · 21–69 = indeterminate · ≥70 เนื้อเดียวกัน = เลือด/โปรตีน (II)",
  "Infected cyst/ abscess: ผนังหนา enhance มีไข้ น้ำขุ่น · calyceal diverticulum: เติมสารทึบรังสีใน excretory phase",
  "Simple cyst ไม่มีอาการ ไม่ต้องเจาะ · เจาะเพื่อรักษาอาการได้น้ำใส ไม่ต้องส่ง cytology",
  "Cystic RCC: นึกถึงเมื่อมีส่วนหนา ≥4 mm หรือ nodule ที่ enhance ไม่เจาะดูดเพื่อวินิจฉัย",
  "สไลด์หน้า 10: \"Transudate-like clear / straw-colored fluid\" · water attenuation"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 10 ระบุตรง ๆ ว่า simple cyst มีของเหลว transudate-like clear/straw-colored และก้อน 10 HU ผนังบางไม่ enhance เข้าเกณฑ์ Bosniak I ของ 2019 (−9 ถึง 20 HU) · ไม่มีจุดที่ขัดกับ guideline ปัจจุบัน เพียงแต่ในเวชปฏิบัติไม่เจาะ simple cyst ที่ไม่มีอาการ",
 mnemonic="<b>'10 HU = น้ำใสสีฟาง · 70 HU = เลือด · Enhance = เนื้อ'</b>",
 guide="Silverman SG, et al. Bosniak Classification, Version 2019 (Radiology 2019;292:475–488); Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease",
 variants=["ก้อนไตที่ CT ไม่ฉีดสี 5 HU และหลังฉีดสี 50 HU → เนื้อ enhance (≥20 HU) ไม่ใช่ซีสต์ ต้องคิดถึง solid mass",
  "ผู้ป่วยมีก้อนน้ำข้าง calyx ที่ delayed phase มีสารทึบรังสีซึมเข้าและมีนิ่วเล็กในถุง → calyceal diverticulum ไม่ใช่ simple cyst",
  "ผู้ป่วยฟอกไตนาน 10 ปี มีซีสต์ไตเล็ก ๆ หลายอันสองข้างในไตที่ฝ่อ → acquired cystic kidney disease ต้องเฝ้าระวัง RCC",
  "ก้อนไตทึบ −40 HU บน CT → ไขมัน ไม่ใช่ของเหลว คิดถึง angiomyolipoma"])

mk(Q, 16, [11],
 stem="A 45-year-old woman has had 8 months of dull, persistent right flank pain that limits her work. CT shows a 9-cm exophytic Bosniak I cyst arising from the lower pole of the right kidney with mild compression of the renal pelvis; urinalysis, stone protocol imaging, and spine evaluation are unremarkable. She wants a single definitive procedure with the lowest chance of recurrence. Which treatment is most appropriate?",
 opts=["Ultrasound-guided percutaneous aspiration",
       "Observation with simple analgesics",
       "Percutaneous aspiration with ethanol sclerotherapy",
       "Laparoscopic radical nephrectomy",
       "Laparoscopic cyst unroofing"],
 interp="Simple cyst (Bosniak I) ขนาด 9 cm ปวดสีข้างเรื้อรังโดยตัดสาเหตุอื่นแล้ว = <b>symptomatic simple cyst</b> → ถามการรักษาแบบครั้งเดียวที่ recurrence ต่ำที่สุด ต้องเทียบ aspiration · sclerotherapy · unroofing",
 why="Simple cyst รักษา<b>เฉพาะเมื่อมีอาการ</b> (มักก้อนใหญ่: ปวดจาก capsule ยืด กด collecting system จน hydronephrosis หรือ segmental ischemia ทำให้ความดันสูง) · ทางเลือกเรียงจากน้อยไปมาก: <b>aspiration</b> อย่างเดียว — ง่ายแต่เยื่อบุซีสต์ยังสร้างน้ำต่อ จึงกลับมาเป็นซ้ำสูง ใช้เป็น diagnostic test ว่าอาการมาจากซีสต์จริงหรือไม่ · <b>aspiration + sclerotherapy</b> (เช่น ethanol 95% คาไว้ราว 20 นาที) ทำลายเยื่อบุ ลด recurrence ต้องฉีดสีตรวจก่อนว่าไม่ต่อกับ collecting system · <b>laparoscopic unroofing (decortication)</b> ตัดผนังซีสต์ส่วนที่ยื่นออกนอกไตทิ้ง ส่งผนังตรวจพยาธิ จี้ฐานซีสต์ แล้วอุดด้วยไขมันรอบไตหรือ omentum ไม่ให้ปิดกลับ — <b>สำเร็จเกิน 90% recurrence ต่ำที่สุด</b> และซีสต์ exophytic แบบนี้เหมาะที่สุด · ไม่ตัดไตทิ้งเพราะเป็นโรค benign · สไลด์หน้า 11 <b>\"Unroof renal cyst\"</b> ลายมือ <b>\"laparo\"</b> และ <b>\"↳ เจาะส่วน superficial แล้วเอาพวก omentum มาอุดรู\"</b>",
 wrong={
  "A":"เจาะดูดอย่างเดียวบรรเทาอาการเร็ว แต่เยื่อบุยังสร้างน้ำจนซีสต์กลับมาบ่อย จึงไม่ใช่การรักษาครั้งเดียวที่ recurrence ต่ำ · จะถูกถ้าหญิงอายุ 45 ปีมี simple cyst 9 cm ที่ไม่แน่ใจว่าอาการปวดมาจากซีสต์หรือจากหลัง จึงเจาะดูดเพื่อทดสอบก่อนตัดสินใจผ่าตัด",
  "B":"เฝ้าดูและยาแก้ปวดเป็นแนวทางของซีสต์ที่ไม่มีอาการหรืออาการน้อยมาก — ผู้ป่วยปวดเรื้อรังจนกระทบงาน 8 เดือน และต้องการการรักษาที่จบ · จะถูกถ้าหญิงอายุ 45 ปีที่ CT พบ simple cyst 9 cm โดยบังเอิญ ไม่มีอาการ ไม่มี hydronephrosis และการทำงานของไตปกติ",
  "C":"Sclerotherapy หลังเจาะดูดลด recurrence ได้มากเมื่อเทียบกับเจาะอย่างเดียว แต่ยังกลับมาเป็นบ่อยกว่า unroofing และซีสต์ใหญ่มากอาจต้องทำซ้ำ · จะถูกถ้าชายอายุ 80 ปี หัวใจล้มเหลวรุนแรง ดมยาสลบไม่ได้ มี simple cyst 8 cm ปวด และฉีดสีแล้วซีสต์ไม่ต่อกับ collecting system",
  "D":"Radical nephrectomy เป็นการรักษามะเร็งไตก้อนใหญ่ที่ partial ทำไม่ได้ — การตัดไตทิ้งทั้งข้างเพราะซีสต์ benign เสียเนื้อไตโดยไม่จำเป็น · จะถูกถ้าชายอายุ 60 ปีแข็งแรงมีก้อน solid enhancing 9 cm อยู่กลางไตชิดขั้วไต ไม่มีการแพร่กระจาย ไตอีกข้างปกติ"},
 trap="เลือก sclerotherapy เพราะไม่ต้องผ่าตัดและ 'ดีกว่าเจาะอย่างเดียว' — แต่โจทย์ถามครั้งเดียวที่ recurrence ต่ำสุด ซึ่งคือ unroofing · sclerotherapy เหมาะกับคนที่ไม่อยากหรือดมยาไม่ได้",
 summary=["Symptomatic simple cyst ที่ต้องการ recurrence ต่ำสุด = laparoscopic unroofing (สำเร็จ &gt;90%)",
  "รักษาเฉพาะเมื่อมีอาการ: ปวดจาก capsule ยืด · กด collecting system · hypertension จาก segmental ischemia",
  "Aspiration อย่างเดียว: กลับมาเป็นซ้ำสูง ใช้เป็น diagnostic test ว่าปวดจากซีสต์จริง",
  "Aspiration + sclerotherapy (ethanol): ลด recurrence · ต้องตัดว่าไม่ต่อกับ collecting system ก่อน",
  "Unroofing: ตัดผนังที่ยื่นนอกไต ส่งพยาธิ จี้ฐาน อุดด้วยไขมันรอบไต/ omentum",
  "ก่อนรักษาต้องยืนยัน Bosniak I/II · ซีสต์ซับซ้อนไม่ใช้วิธีเหล่านี้",
  "สไลด์หน้า 11 ลายมือ \"cyst ใหญ่\" เหนือ symptomatic · ดาวแดงหน้า Unroof renal cyst"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 11 วางดาวแดงที่ Unroof renal cyst พร้อมลายมือ laparo และวิธีอุดด้วย omentum · Campbell-Walsh-Wein 13e (2025) ระบุว่า laparoscopic decortication สำเร็จสูงสุดและ recurrence ต่ำสุด ส่วน sclerotherapy เป็นทางเลือก minimally invasive ที่สำเร็จน้อยกว่า · ไม่มีจุดขัดกับปัจจุบัน",
 mnemonic="<b>'เจาะ = กลับมา · ฉีด = ลดลง · เปิดหลังคา = จบ'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease and laparoscopic renal cyst decortication; EAU Guidelines on Renal Cell Carcinoma 2025 (Bosniak I–II benign)",
 variants=["Simple cyst ปวดที่อยู่ลึกใน parenchyma ติด renal sinus (parapelvic) → unroofing ยากเสี่ยงบาดเจ็บ collecting system พิจารณาเทคนิคเฉพาะโดยผู้เชี่ยวชาญ",
  "ระหว่าง laparoscopic unroofing พบผนังซีสต์ด้านในมีปุ่มเนื้อ → ตัดชิ้นเนื้อด่วน frozen section ก่อนจบการผ่าตัด",
  "ผู้ป่วยความดันสูงขึ้นใหม่ มีซีสต์ใหญ่กดเนื้อไตบางส่วนจนขาดเลือด (renin สูง) → รักษาซีสต์แล้วความดันอาจลดลง",
  "ก่อนฉีด ethanol เข้าซีสต์ ฉีดสีเข้าซีสต์พบรั่วเข้า calyx → ห้ามฉีด sclerosant เปลี่ยนเป็น unroofing"])
save(Q, OUT)

mk(Q, 17, [11],
 stem="A 50-year-old man's painful simple renal cyst recurred three months after aspiration. Best explanation and next option?",
 opts=["Missed malignancy; proceed to radical nephrectomy",
       "Infected cyst; give prolonged antibiotics alone",
       "Urine leak forming a urinoma; insert a ureteric stent",
       "Lining epithelium refills it; add sclerotherapy",
       "Underlying ADPKD; start tolvaptan to slow cyst growth"],
 interp="Simple cyst ที่มีอาการ เจาะดูดแล้วกลับมาใหม่ใน 3 เดือน → ถามว่าทำไมกลับมาและทำอะไรต่อ ต้องใช้หลักว่า aspiration เอาแค่น้ำออกแต่เยื่อบุยังอยู่ จึงต้องทำลายเยื่อบุ (sclerotherapy) หรือ unroof",
 why="ผนังด้านในของ simple cyst เป็น<b>เยื่อบุชั้นเดียวที่ยังสร้าง/ซึมของเหลว</b>ต่อเนื่อง การเจาะดูด (aspiration) เอาน้ำออกแต่<b>ไม่ได้กำจัดเยื่อบุ</b> ซีสต์จึงกลับมาเต็มใหม่ได้บ่อย (รายงาน recurrence ตั้งแต่ราวหนึ่งในสามจนถึงเกินครึ่ง โดยเฉพาะซีสต์ใหญ่) — การกลับมาแบบนี้เป็น<b>ธรรมชาติที่คาดได้</b> ไม่ได้แปลว่ามีมะเร็งซ่อน ถ้าภาพยังเป็น Bosniak I · ขั้นถัดไปที่ไม่ต้องผ่าตัดคือ <b>aspiration + sclerotherapy</b>: เจาะ ฉีดสีดูว่า<b>ไม่ต่อกับ collecting system</b> แล้วฉีด sclerosant เช่น <b>ethanol 95%</b> (ปริมาณราว 10–25% ของน้ำที่ดูดออก) คาไว้ราว 20 นาทีให้เยื่อบุเสื่อมแล้วดูดออก อาจทำซ้ำได้ — ลด recurrence ได้ชัด · ถ้ายังกลับมาหรือผู้ป่วยต้องการครั้งเดียวจบ → <b>laparoscopic unroofing</b> · ระหว่างนี้ควรยืนยันว่ายังเป็น simple cyst ถ้าผนังหนาหรือมีปุ่ม ต้องจัด Bosniak ใหม่ · สไลด์หน้า 11 ลายมือท้าย Aspiration <b>\"เดี๋ยวก็เป็นซ้ำ\"</b> และ bullet ถัดมา <b>\"Sclerosing therapy\"</b>",
 wrong={
  "A":"มะเร็งที่หลบซ่อนต้องมีหลักฐานบนภาพ เช่นผนังหนา ≥4 mm หรือ nodule ที่ enhance — การกลับมาของ simple cyst หลังเจาะเป็นเรื่องปกติ และถึงเป็นมะเร็งก็มักผ่าตัดแบบ partial · จะถูกถ้าผู้ป่วยมีซีสต์ไตที่ CT ใหม่พบ enhancing solid component 5 cm ลุกลามเข้า renal hilum ทำ partial ไม่ได้ ไตอีกข้างปกติ",
  "B":"ยาปฏิชีวนะที่เข้าซีสต์ได้ (เช่น fluoroquinolone) ใช้กับ infected cyst ขนาดเล็กที่ตอบสนองดี — ผู้ป่วยในโจทย์ไม่มีไข้หรือหลักฐานติดเชื้อ · จะถูกถ้าหญิง 50 ปีหลังเจาะดูดซีสต์ไต 2 สัปดาห์มีไข้ ปวดสีข้าง ซีสต์กลับมา 3 cm ผนังหนา enhance มีตะกอน และไข้ลงใน 48 ชั่วโมงหลังให้ยา",
  "C":"Urinoma คือปัสสาวะรั่วออกนอก collecting system มักหลังบาดเจ็บหรือหัตถการ ระบายด้วย ureteric stent — simple cyst ไม่ต่อกับระบบทางเดินปัสสาวะ · จะถูกถ้าผู้ป่วยหลังเจาะดูดซีสต์ข้าง renal pelvis มีก้อนน้ำกลับมาใน 1 สัปดาห์ และ excretory phase เห็นสารทึบรังสีรั่วจาก pelvis ที่ถูกเข็มแทงเข้าก้อนน้ำนั้น",
  "E":"Tolvaptan (V2 antagonist) ชะลอการโตของซีสต์และการเสื่อมของไตใน ADPKD ที่เสี่ยงเสื่อมเร็ว — ไม่ใช้กับ simple cyst เดี่ยว · จะถูกถ้าชาย 35 ปีเจาะดูดซีสต์ไตที่ปวดแล้วกลับมา ตรวจต่อพบไตโตสองข้างซีสต์นับไม่ถ้วน แม่ฟอกไต eGFR 60 และ Mayo class 1D"},
 trap="คิดว่า 'เจาะแล้วกลับมา = ต้องมีอะไรผิดปกติซ่อนอยู่' จนเลือกผ่าตัดใหญ่ — การกลับมาของ simple cyst หลัง aspiration เกิดจากเยื่อบุยังอยู่ ซึ่งเป็นเหตุผลที่ต้องเพิ่ม sclerosant หรือ unroof ไม่ใช่ตัดไต",
 summary=["Aspiration อย่างเดียว → ซีสต์กลับมาบ่อยเพราะเยื่อบุยังสร้างน้ำ → เพิ่ม sclerotherapy หรือ unroofing",
  "Sclerotherapy: ฉีดสีตรวจว่าไม่ต่อ collecting system ก่อน · ethanol 95% ราว 10–25% ของปริมาตรที่ดูด คาราว 20 นาที",
  "Unroofing (laparoscopic) recurrence ต่ำสุด เหมาะเมื่อ sclerotherapy ล้มเหลวหรือต้องการจบครั้งเดียว",
  "การกลับมาของซีสต์ไม่ใช่สัญญาณมะเร็ง ถ้าภาพยังเป็น Bosniak I · มีส่วนหนาหรือ nodule → จัด Bosniak ใหม่",
  "Infected cyst: ยาที่เข้าซีสต์ได้ (fluoroquinolone) ± ระบายถ้าใหญ่หรือไม่ตอบสนอง",
  "สไลด์หน้า 11 ลายมือ \"เดี๋ยวก็เป็นซ้ำ\" ท้าย Aspiration"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือ \"เดี๋ยวก็เป็นซ้ำ\" บนสไลด์หน้า 11 คือเหตุผล และ Sclerosing therapy เป็นขั้นถัดไปในรายการเดียวกัน · Campbell-Walsh-Wein 13e (2025) ให้ sclerotherapy ลด recurrence เทียบกับเจาะอย่างเดียว และ unroofing ดีที่สุด · สไลด์ไม่ได้ให้ตัวเลข recurrence และตัวเลขในงานวิจัยกว้างมาก จึงไม่ใช้ตัวเลขตัดสิน",
 mnemonic="<b>'ดูดน้ำไม่ดูดผนัง = น้ำกลับมา → ฉีด ethanol ฆ่าผนัง'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease: percutaneous aspiration, sclerotherapy and laparoscopic decortication",
 variants=["ฉีดสีเข้าซีสต์ก่อนทำ sclerotherapy แล้วเห็นสารทึบรังสีเข้า calyx → ห้ามฉีด ethanol เพราะทำลาย urothelium จนตีบ",
  "หลังฉีด ethanol ซีสต์ยังกลับมาเป็นครั้งที่สอง ผู้ป่วยแข็งแรง → laparoscopic unroofing",
  "เจาะดูดซีสต์ 10 cm แล้วอาการปวดหายสนิท 2 เดือน → ยืนยันว่าอาการมาจากซีสต์ เหมาะจะรักษาถาวรต่อ",
  "น้ำที่ดูดจากซีสต์ที่คิดว่า simple กลับเป็นเลือดสด → หยุด ไม่ฉีด sclerosant ส่ง CT/MRI renal mass protocol จัด Bosniak ใหม่"])

mk(Q, 18, [8, 12],
 stem="A 61-year-old man has contrast-enhanced CT for diverticulitis follow-up. An incidental 5-cm cystic mass in the right kidney contains a 1.2-cm soft-tissue nodule with obtuse margins arising from the posterior wall, which enhances from 32 HU to 85 HU. The remaining wall is thin and smooth. How should this lesion be classified, and what is its approximate risk of malignancy?",
 opts=["Bosniak IV, malignant in about 75 to 90 percent",
       "Bosniak III, malignant in about half of cases",
       "Bosniak IIF, mostly benign and followed with imaging",
       "Bosniak II, benign with no follow-up needed",
       "Bosniak I, malignant in essentially no cases"],
 interp="ซีสต์ไตที่มี <b>soft-tissue nodule 1.2 cm ขอบป้าน enhance ชัด</b> (เพิ่ม 53 HU) → ถามว่าจัด Bosniak class ใดและเสี่ยงมะเร็งเท่าไร ต้องใช้เกณฑ์ nodule ของ Bosniak 2019",
 why="ตัวตัดสิน <b>Bosniak IV</b> คือ<b>enhancing nodule</b> — นิยาม 2019: ปุ่มนูนขอบป้าน<b>กว้าง/สูง ≥4 mm</b> หรือปุ่มนูน<b>ขอบแหลม (acute margin) ขนาดใดก็ได้</b> ที่ enhance (เพิ่ม ≥20 HU = enhance ชัด) · ถ้าเป็นแค่ผนัง/septa หนา ≥4 mm หรือปุ่มขอบป้าน ≤3 mm = III · ส่วนเนื้อที่ enhance คือเนื้องอกมีเลือดเลี้ยง ไม่ใช่ลิ่มเลือดหรือ debris (ซึ่งไม่ enhance) · ก้อน IV ส่วนใหญ่เป็น <b>cystic RCC</b> (มักเป็น clear cell หรือ papillary ที่มีการตายเป็นโพรง) <b>โอกาสมะเร็งราว 75–90%</b> ตามสไลด์ (งานวิจัยใช้เกณฑ์ 2019 รายงานสูงถึงราว 90%) ที่เหลือเป็น benign เช่น mixed epithelial and stromal tumor หรือ cyst อักเสบ · รายงานมาตรฐานเขียนว่า large majority malignant ให้ปรึกษา urology และดูแลเหมือน localized RCC · nodule ในโจทย์ 1.2 cm ขอบป้าน enhance 53 HU = IV ชัดเจน · สไลด์หน้า 12 <b>\"Category IV (cystic RCC) · Soft tissue component with enhancement · Risk of malignancy 75-90%\"</b> ลายมือ <b>\"มี solid component\"</b>",
 wrong={
  "B":"Bosniak III คือผนัง/septa หนา ≥4 mm หรือขรุขระที่ enhance แต่ยังไม่มี nodule เสี่ยงมะเร็งราวครึ่งหนึ่ง — nodule 1.2 cm ทำให้ข้ามไป IV · จะถูกถ้าชายอายุ 61 ปีมีซีสต์ไต 5 cm ผนังด้านหลังหนาเรียบ 5 mm ที่ enhance โดยไม่มีปุ่มนูนหรือ nodule",
  "C":"Bosniak IIF คือผนัง/septa หนาเรียบ 3 mm หรือ septa บาง ≥4 เส้นที่ enhance ส่วนใหญ่ benign ติดตาม 5 ปี — ไม่มีส่วนเนื้อ · จะถูกถ้าผู้ป่วยมีซีสต์ไต 5 cm ที่มี septa บางเรียบ ≤2 mm จำนวน 5 เส้น enhance เล็กน้อย ไม่มีส่วนหนา",
  "D":"Bosniak II คือซีสต์ผนังบาง ≤2 mm มี septa บาง 1–3 เส้น หรือเนื้อเดียวกันทึบ ≥70 HU บน CT ไม่ฉีดสี จัดว่า benign ไม่ต้องติดตาม · จะถูกถ้าผู้ป่วยมีซีสต์ไต 5 cm ผนังบางเรียบ มี septa บาง 2 เส้น ไม่มีส่วนหนาหรือ nodule",
  "E":"Bosniak I คือ simple cyst ผนังบาง ≤2 mm ทึบ −9 ถึง 20 HU ไม่มี septa/calcification ความเสี่ยงมะเร็ง ~0% · จะถูกถ้าผู้ป่วยมีซีสต์ไต 5 cm ทึบ 8 HU ผนังบางเรียบ ไม่มี septa หรือ calcification และไม่มีส่วนเนื้อ"},
 trap="สับสน 'ผนังหนา' กับ 'nodule' จนตอบ III — ให้ถามว่ามี<b>ก้อนเนื้อยื่นที่ enhance</b>หรือไม่: มี (≥4 mm ขอบป้าน หรือขอบแหลมขนาดใดก็ได้) = IV ทันที ไม่ว่าผนังส่วนอื่นจะบางแค่ไหน",
 summary=["Bosniak IV = enhancing nodule (≥4 mm ขอบป้าน หรือขอบแหลมขนาดใดก็ได้) → cystic RCC มะเร็งราว 75–90%",
  "III = ผนัง/septa หนา ≥4 mm หรือขรุขระ (ปุ่มขอบป้าน ≤3 mm) ที่ enhance → ~50%",
  "Enhancement: เพิ่ม ≥20 HU = enhance · 10–19 HU = equivocal · debris/ลิ่มเลือดไม่ enhance",
  "IV จัดการเหมือน localized RCC: ผ่าตัด เน้น partial nephrectomy (EAU 2025 strong)",
  "Cystic RCC มักเกรดต่ำ พยากรณ์ดีกว่า solid RCC ขนาดเท่ากัน",
  "สไลด์หน้า 12 ลายมือ \"มี solid component\" · \"คิดถึง CA ไว้ก่อน\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — nodule ขอบป้าน 1.2 cm ที่ enhance ครบเกณฑ์ IV ในตารางสไลด์หน้า 8 และสไลด์หน้า 12 ให้ตัวเลข 75–90% · งานวิจัยที่ใช้ Bosniak 2019 รายงาน IV เป็นมะเร็งราว 85–90% ซึ่งอยู่ในช่วงเดียวกัน · ไม่มีจุดขัดกับ EAU Guidelines RCC 2025",
 mnemonic="<b>'IV = มีก้อนเนื้อ (nodule) = มะเร็งเกือบหมด'</b>",
 guide="Silverman SG, et al. Bosniak Classification, Version 2019 (Radiology 2019;292:475–488); EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["ซีสต์ไตมีปุ่มนูน 2 mm ขอบแหลม (acute angle) ที่ enhance → Bosniak IV แม้ขนาดเล็กกว่า 4 mm",
  "ซีสต์ไตมีก้อนข้างในที่ไม่ enhance เลยทั้ง CT และ MRI subtraction และเปลี่ยนตำแหน่งตามท่า → debris/ลิ่มเลือด ไม่ใช่ nodule",
  "ซีสต์ไตมีปุ่มขอบป้านสูง 3 mm enhance → Bosniak III (irregular wall) ไม่ใช่ IV",
  "ผู้ป่วยแพ้สารทึบรังสีรุนแรงต้องจัด Bosniak → MRI ฉีด gadolinium ใช้เกณฑ์ nodule เดียวกัน"])

mk(Q, 19, [12],
 stem="A 57-year-old woman who is otherwise healthy, with normal renal function, has a 3.5-cm Bosniak IV cystic mass in the lower pole of the left kidney containing an enhancing mural nodule. The contralateral kidney is normal, and chest and abdominal imaging show no lymphadenopathy or metastases. What is the most appropriate management?",
 opts=["Active surveillance with serial imaging",
       "Imaging at 6 and 12 months, then yearly to 5 years",
       "Percutaneous aspiration with ethanol sclerotherapy",
       "Surgical excision, preferably partial nephrectomy",
       "Systemic therapy with an immune checkpoint inhibitor"],
 interp="<b>Bosniak IV</b> 3.5 cm ขั้วล่าง ผู้ป่วยแข็งแรง ไตอีกข้างปกติ ไม่มีการแพร่กระจาย = cystic RCC ระยะ cT1a → ถามการรักษา ต้องใช้หลักว่า IV ดูแลเหมือน localized RCC คือผ่าตัด",
 why="Bosniak IV เป็นมะเร็งราว <b>75–90%</b> จึงดูแล<b>เหมือน localized RCC</b> (EAU 2025 strong) · ในผู้ป่วย fit ก้อน ≤4 cm (cT1a) มาตรฐานคือ<b>ผ่าตัดเอาก้อนออก</b> โดยเน้น <b>partial nephrectomy (nephron-sparing)</b> ทั้ง open, laparoscopic หรือ robotic เพราะผลมะเร็งเท่า radical แต่รักษาการทำงานของไตและลดโรคหัวใจหลอดเลือดระยะยาว · ข้อเทคนิคสำคัญของ cystic mass คือ<b>อย่าให้ซีสต์แตก</b>ในแผล (เสี่ยงเซลล์มะเร็งกระจาย) ตัดให้มี margin เนื้อไตปกติรอบ · ไม่ต้อง biopsy ก่อนผ่าตัดในคน fit เพราะผลไม่เปลี่ยนแผน · ไม่เจาะดูด/ฉีด sclerosant เพราะเป็นการรักษาซีสต์ benign และเสี่ยงทำให้มะเร็งกระจาย · cystic RCC มักเกรดต่ำ ผลหลังผ่าตัดดีมาก · active surveillance/ ablation เก็บไว้สำหรับผู้สูงอายุหรือโรคร่วมมาก · สไลด์หน้า 12 ไฮไลต์ <b>\"Surgical excision\"</b> และลายมือ <b>\"↓ คิดถึง CA ไว้ก่อน\"</b>",
 wrong={
  "A":"Active surveillance ใช้กับ small renal mass ในผู้สูงอายุหรือโรคร่วมมากที่อายุขัยจำกัด หรือเป็นทางเลือกร่วมตัดสินใจใน Bosniak III — ไม่ใช่ IV ในคนแข็งแรงอายุ 57 ปี · จะถูกถ้าชายอายุ 84 ปี หัวใจล้มเหลวรุนแรงและ COPD ระยะท้าย มีก้อนไต cT1a 2 cm โดยบังเอิญ",
  "B":"CT 6, 12 เดือนแล้วรายปีถึง 5 ปีคือตาราง Bosniak IIF ที่ส่วนใหญ่ benign — IV ส่วนใหญ่เป็นมะเร็ง การรอถึง 5 ปีอาจปล่อยให้ลุกลาม · จะถูกถ้าหญิงอายุ 57 ปีมีซีสต์ไต 3.5 cm ผนังหนาเรียบ 3 mm enhance ไม่มี nodule",
  "C":"เจาะดูดและฉีด ethanol ใช้กับ simple cyst ที่มีอาการเพื่อทำลายเยื่อบุ — ห้ามทำกับก้อนที่น่าจะเป็นมะเร็งเพราะไม่ได้กำจัดเนื้องอกและเสี่ยงกระจาย · จะถูกถ้าชายอายุ 75 ปีดมยาสลบไม่ได้ มี simple cyst 9 cm ปวดสีข้าง เจาะแล้วกลับมาใหม่ และซีสต์ไม่ต่อกับ collecting system",
  "E":"Immune checkpoint inhibitor (± TKI) เป็นการรักษามาตรฐานของ metastatic clear cell RCC — ก้อนในโจทย์ยังอยู่เฉพาะที่ ผ่าตัดหายขาดได้ · จะถูกถ้าชายอายุ 57 ปีมี clear cell RCC แพร่กระจายไปปอดหลายก้อนและกระดูก IMDC intermediate risk"},
 trap="คิดว่า 'cystic' = ไม่ร้ายแรง จึงเลือกติดตามหรือเจาะดูด — การมี enhancing nodule เปลี่ยนก้อนเป็นมะเร็งจนกว่าจะพิสูจน์ได้ว่าไม่ใช่ · ในคน fit คำตอบคือผ่าตัด และเน้น partial เพราะก้อนเล็กอยู่ขั้วไต",
 summary=["Bosniak IV ในผู้ป่วย fit = ผ่าตัดเหมือน localized RCC · cT1a เน้น partial nephrectomy",
  "เทคนิค: ตัดพร้อม margin เนื้อไตปกติ · ระวังซีสต์แตก (spillage)",
  "ไม่ต้อง biopsy ก่อนผ่าตัดในคน fit · ไม่เจาะดูดหรือฉีด sclerosant ก้อนซับซ้อน",
  "Active surveillance/ ablation: ผู้สูงอายุ โรคร่วมมาก อายุขัยจำกัด",
  "Metastatic clear cell RCC: IO ± TKI (เช่น pembrolizumab + axitinib, nivolumab + ipilimumab) ไม่ใช่ผ่าตัดอย่างเดียว",
  "สไลด์หน้า 12: \"Surgical excision\" · ลายมือ \"คิดถึง CA ไว้ก่อน\""],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 12 ไฮไลต์ Surgical excision สำหรับ Category IV · EAU Guidelines RCC 2025 ให้ดูแล Bosniak IV เหมือน localized RCC (strong) และให้ partial nephrectomy เป็นมาตรฐานของ T1 เมื่อทำได้ · สไลด์ไม่ได้ระบุชนิดการผ่าตัด คำว่า preferably partial มาจาก guideline ปัจจุบัน",
 mnemonic="<b>'IV = ผ่า (ส่วนเดียวถ้าได้) อย่าเจาะ อย่ารอ'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Guidelines Kidney Cancer 2025–2026; AUA Guideline Renal Mass and Localized Renal Cancer (2021, amended)",
 variants=["Bosniak IV 3 cm ในผู้ป่วยที่มีไตข้างเดียว (solitary kidney) → partial nephrectomy เป็นทางเลือกแรกเพื่อเลี่ยงการฟอกไต",
  "Bosniak IV 2.5 cm ในชายอายุ 82 ปีโรคร่วมมาก ไม่อยากผ่าตัด → biopsy ส่วน solid แล้วพิจารณา thermal ablation หรือ active surveillance",
  "Bosniak IV 9 cm อยู่กลางไตกินถึง renal sinus ในผู้ป่วย fit → radical nephrectomy",
  "พยาธิหลังผ่าตัด Bosniak IV เป็น multilocular cystic renal neoplasm of low malignant potential → พยากรณ์ดีมาก ติดตามตามแนวทาง low-risk"])

mk(Q, 20, [13],
 stem="A 40-year-old woman's resected renal mass shows thick-walled vessels, smooth muscle, and mature adipocytes. What is the diagnosis?",
 opts=["Angiomyolipoma",
       "Clear cell renal cell carcinoma",
       "Renal oncocytoma",
       "Retroperitoneal liposarcoma",
       "Renal leiomyoma"],
 interp="ชิ้นเนื้อก้อนไตมี 3 องค์ประกอบ: <b>หลอดเลือดผนังหนา + กล้ามเนื้อเรียบ + ไขมันโตเต็มที่</b> ในหญิงวัยกลางคน → ถามชื่อรอยโรค ต้องแปลชื่อโรคจากองค์ประกอบ Angio-myo-lipoma",
 why="<b>Angiomyolipoma (AML)</b> เป็น<b>เนื้องอก benign</b> ที่พบบ่อยที่สุดของไตที่เป็น solid ชื่อบอกองค์ประกอบครบ: <b>Angio</b> = หลอดเลือดผนังหนา (dysmorphic, ไม่มี elastic lamina สมบูรณ์ จึงโป่งพองและแตกง่าย) · <b>myo</b> = smooth muscle · <b>lipoma</b> = mature adipocyte · จัดอยู่ในกลุ่ม <b>PEComa</b> (perivascular epithelioid cell) ย้อม <b>HMB-45/ Melan-A</b> (melanocytic marker) ร่วมกับ SMA บวก ซึ่งช่วยแยกจาก sarcoma · พบใน<b>หญิง</b>มากกว่า (มี hormone receptor โตเร็วขึ้นช่วงตั้งครรภ์) ราว 80% เป็น sporadic ก้อนเดี่ยว อีกส่วนสัมพันธ์ <b>tuberous sclerosis complex</b> (หลายก้อนสองข้าง อายุน้อย) · ความสำคัญทางคลินิกคือ<b>เลือดออกเอง</b>เข้า retroperitoneum (Wunderlich syndrome) จากหลอดเลือดโป่ง · ชนิด <b>epithelioid AML</b> พบน้อยแต่อาจเป็นมะเร็ง · บนภาพหาไขมันในก้อนเพื่อวินิจฉัย · สไลด์หน้า 13 <b>\"Angiomyolipoma (AML) · BENIGN TUMOR\"</b> ลายมือ Angio <b>\"เส้นเลือด\"</b> · myo <b>\"muscle\"</b> · lipom <b>\"ไขมัน\"</b>",
 wrong={
  "B":"Clear cell RCC มีเซลล์ cytoplasm ใส (glycogen และ lipid) ในเครือข่ายหลอดเลือดฝอยบาง (chicken-wire) ก้อนสีเหลืองทอง แต่ไม่มี adipocyte จริงหรือหลอดเลือดผนังหนา · จะถูกถ้าชาย 60 ปีผ่าตัดก้อนไตสีเหลืองทองมีเลือดออก/เนื้อตาย กล้องพบเซลล์ cytoplasm ใสในเครือข่ายหลอดเลือดฝอยบาง",
  "C":"Oncocytoma เป็นเนื้องอก benign สีน้ำตาลเข้ม (mahogany) มัก central scar เซลล์ cytoplasm แดงเป็นเม็ดละเอียดจาก mitochondria จำนวนมาก ไม่มีไขมันหรือกล้ามเนื้อ · จะถูกถ้าชายอายุ 65 ปีผ่าตัดก้อนไตสีน้ำตาลเข้มมี central stellate scar กล้องพบเซลล์ eosinophilic granular เรียงเป็นรัง",
  "D":"Liposarcoma ของ retroperitoneum เป็นมะเร็งไขมันที่ดันไต (ไม่มี claw sign หรือรอยแหว่งของเนื้อไต) ไม่มีหลอดเลือดผนังหนาผิดปกติ ย้อม MDM2 บวก · จะถูกถ้าชายอายุ 60 ปีมีก้อนไขมันขนาดใหญ่ใน retroperitoneum ดันไตไปด้านหน้า เนื้อไตไม่มีรอยแหว่ง ผลชิ้นเนื้อพบ lipoblast และ MDM2 amplification",
  "E":"Renal leiomyoma เป็นเนื้องอก benign จากกล้ามเนื้อเรียบ มักเกิดที่ renal capsule มีแต่ spindle cell ไม่มีไขมันหรือหลอดเลือดผนังหนาผิดปกติ · จะถูกถ้าหญิงอายุ 40 ปีผ่าตัดก้อนเล็กใต้ capsule ไต ผลชิ้นเนื้อพบ spindle cell ของกล้ามเนื้อเรียบล้วน desmin บวก HMB-45 ลบ"},
 trap="เห็นคำว่าไขมันแล้วตอบ liposarcoma หรือเห็นเซลล์ใสแล้วนึกถึง clear cell RCC — ต้องใช้<b>ครบ 3 องค์ประกอบ</b> หลอดเลือดผนังหนา + กล้ามเนื้อเรียบ + ไขมันโตเต็มที่ = AML",
 summary=["AML = Angio (หลอดเลือดผนังหนา) + myo (smooth muscle) + lipoma (mature fat) → benign solid tumor",
  "กลุ่ม PEComa: HMB-45/ Melan-A บวก + SMA บวก",
  "หญิงมากกว่าชาย · ราว 80% sporadic ก้อนเดี่ยว · ที่เหลือสัมพันธ์ tuberous sclerosis (หลายก้อนสองข้าง)",
  "ภาวะแทรกซ้อนสำคัญ: เลือดออกเองเข้า retroperitoneum (Wunderlich) จากหลอดเลือดโป่ง",
  "Epithelioid AML พบน้อย อาจเป็นมะเร็ง",
  "Clear cell RCC: เซลล์ใส chicken-wire · oncocytoma: mahogany central scar · liposarcoma: ดันไต MDM2",
  "สไลด์หน้า 13 ลายมือ \"solid lesion\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 13 ใช้รูป H&amp;E ที่มี smooth muscle (M) ไขมัน (F) และหลอดเลือดผนังหนา พร้อมลายมือแปลชื่อทีละส่วน · WHO 2022 (Urinary and Male Genital Tumours 5th ed.) จัด AML เป็น mesenchymal tumor กลุ่ม PEComa ซึ่งสอดคล้อง · สไลด์เขียนเพียง BENIGN TUMOR ไม่ได้กล่าวถึง epithelioid AML ที่อาจเป็นมะเร็ง",
 mnemonic="<b>'AML = เส้น-กล้าม-มัน (Angio-Myo-Lipoma)'</b>",
 guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign renal tumors; EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["เด็กอายุ 12 ปีมีชักและ facial angiofibroma US พบก้อนไขมันในไตสองข้างหลายก้อน → AML ใน tuberous sclerosis complex",
  "หญิงมี AML ปวดสีข้างเฉียบพลัน ความดันต่ำ CT มีเลือดรอบไต → Wunderlich syndrome ทำ selective angioembolization",
  "ผลชิ้นเนื้อก้อนไตเป็นเซลล์ epithelioid HMB-45 บวก มี atypia และ necrosis แทบไม่มีไขมัน → epithelioid AML ที่อาจร้าย ติดตามเหมือนมะเร็ง",
  "ก้อนไขมัน retroperitoneum ที่มีรอยแหว่งของเนื้อไตและหลอดเลือดใหญ่เข้าก้อน → exophytic AML ไม่ใช่ liposarcoma"])
save(Q, OUT)

# ---------- ตัดความยาว 8 ธ.ค. (ผู้ใช้สั่ง: ยาวเท่า Gen Sx / 78 / L28 ไม่เกิน — เนื้อหา/คำตอบเดิม) ----------
Q["11"]["interp"]="ซีสต์ไตผนังหนาขึ้นเล็กน้อย 3 mm enhance ไม่มี nodule = <b>Bosniak IIF</b> ในคนทั่วไป → ถามตารางติดตาม · หลัก: IIF ส่วนใหญ่ benign แต่ต้องดูว่า morphology เปลี่ยนเป็น III/IV หรือไม่"
Q["11"]["why"]="ตัว <b>F</b> ใน IIF คือ <b>Follow-up</b> — Bosniak 2019 จัดเข้า IIF เมื่อผนังหรือ septa หนาขึ้นเรียบ ๆ <b>3 mm</b> และ enhance หรือมี septa บางเรียบ <b>≥4 เส้น</b> · ก้อนกลุ่มนี้<b>ส่วนใหญ่ benign</b> (มะเร็งราว 5–10%) และถ้าเป็นมะเร็งก็แทบทั้งหมด <b>indolent</b> จึงไม่ผ่าตัดทันที แต่ไม่ปล่อยเหมือน I/II เพราะส่วนน้อยหนาขึ้นจนเป็น III/IV · ตารางมาตรฐานคือ <b>imaging ที่ 6 และ 12 เดือน แล้วปีละครั้งจนครบ 5 ปี</b> ด้วย CT หรือ MRI · ดู <b>morphologic change</b> — หนา ≥4 mm/ขรุขระ (→ III) หรือ enhancing nodule (→ IV) จึงส่ง urology · ขนาดโตอย่างเดียวไม่ใช่เกณฑ์ upgrade · ครบ 5 ปีไม่เปลี่ยน = เลิกติดตาม · สไลด์หน้า 8 ลายมือที่ปลายวงเล็บตรง IIF <b>\"follow up\"</b> และหน้า 9 <b>\"Generally, Bosniak IIF masses are followed by imaging at 6 months and 12 months, then annually for a total of 5 years\"</b>"
Q["11"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงประโยคใน Table 4 ของ Bosniak 2019 บนสไลด์หน้า 9 และลายมือหน้า 8 'follow up' ที่ IIF · EAU RCC 2025 ก็ติดตาม IIF ถึง 5 ปี · สไลด์ไม่ระบุ modality ในทางปฏิบัติใช้ modality เดิมเพื่อเทียบ หรือ MRI ลดรังสีในคนอายุน้อย"
Q["11"]["variants"]=["IIF ติดตาม 12 เดือนพบ septum หนาขึ้นเป็น 5 mm และ enhance → upgrade เป็น III ส่ง urology", "IIF ติดตามครบ 5 ปี morphology ไม่เปลี่ยน แม้ขนาดโตขึ้น 4 mm → เลิกติดตามได้", "ติดตาม IIF แล้ว CT ครั้งถัดไปพบ enhancing nodule 6 mm ขอบป้าน → Bosniak IV ส่งผ่าตัด", "MRI พบซีสต์ไต heterogeneously hyperintense บน fat-saturated T1 ไม่มี nodule → IIF แบบ MRI ติดตามตารางเดียวกัน"]
Q["11"]["wrong"]["A"]="ไม่ต้องติดตามเป็นคำแนะนำของ Bosniak I/II ที่ benign จริง — IIF ยังเปลี่ยน morphology ได้ · จะถูกถ้าซีสต์ไต 3 cm ผนังบาง ≤2 mm มี septa บางเรียบ 2 เส้น enhance เล็กน้อย ไม่มี nodule (Bosniak II)"
Q["11"]["wrong"]["B"]="ตรวจภาพทุก 1–2 ปีตลอดชีวิตเป็นแนวทางของ hereditary RCC syndrome ที่ก้อนเกิดใหม่ได้ตลอด ไม่ใช่ IIF ในคนทั่วไป · จะถูกถ้าชาย 25 ปีเป็น von Hippel–Lindau (เคยผ่าตัด cerebellar hemangioblastoma) มีซีสต์ไตสองข้าง"
Q["11"]["wrong"]["C"]="ผ่าตัดเพราะส่วนใหญ่เป็นมะเร็งคือหลักของ Bosniak IV (มะเร็งราว 75–90%) — IIF ส่วนใหญ่ benign ผ่าตัดทันทีเป็น overtreatment · จะถูกถ้าชาย 55 ปีแข็งแรงมีซีสต์ไต 3 cm ที่มี enhancing nodule 8 mm ขอบป้าน ไม่มีการแพร่กระจาย"
Q["11"]["wrong"]["D"]="ตรวจซ้ำหลังให้ยาปฏิชีวนะใช้กับ infected cyst หรือ renal abscess ที่หน้าตาเหมือนซีสต์ผนังหนา — ไม่มีไข้หรือหลักฐานติดเชื้อ · จะถูกถ้าหญิงเบาหวานมีไข้ ปวดสีข้าง pyuria CT พบก้อนน้ำผนังหนาในไต ให้ยาแล้วต้องตรวจภาพซ้ำยืนยันว่ายุบ"
Q["12"]["interp"]="ซีสต์ไต septum หนา 5 mm ขรุขระ enhance ไม่มี nodule = <b>Bosniak III</b> ในหญิงแข็งแรง → ถามขั้นต่อไป · หลัก: III มะเร็งราวครึ่งหนึ่ง ต้องดูแลแบบก้อนมะเร็งไต ไม่ใช่ติดตามแบบ IIF"
Q["12"]["why"]="Bosniak 2019 จัด <b>III</b> เมื่อผนังหรือ septa <b>หนา ≥4 mm</b> หรือ<b>ขรุขระ</b> (ปุ่มนูนขอบป้าน ≤3 mm) และ <b>enhance</b> แต่ยังไม่มี nodule · โอกาสเป็นมะเร็ง<b>ราว 50%</b> (intermediate probability) ส่วนที่เป็นมะเร็งมักเป็น clear cell RCC เกรดต่ำหรือ multilocular cystic renal neoplasm ที่พยากรณ์โรคดี · รายงานมาตรฐานจึงให้<b>ปรึกษา urology</b> และหลักเดิมคือ<b>ดูแลเหมือน localized RCC</b> — ผู้ป่วยแข็งแรงก้อน 4 cm ส่วนใหญ่ได้ <b>partial nephrectomy</b> · EAU 2025 ให้ <b>active surveillance</b> เป็นทางเลือกร่วมตัดสินใจได้ใน III เพราะมะเร็งกลุ่มนี้มักโตช้า แต่ต้องตัดสินโดย urologist · ไม่เจาะดูดหรือฉีด sclerosant เพราะ cytology ไวต่ำและเสี่ยงเซลล์มะเร็งหกกระจาย · สไลด์หน้า 8 ลายมือคร่อม III–IV <b>\"treat เหมือน CA\"</b> และหน้า 9 ลายมือใต้ Bosniak III <b>\"50:50\"</b>"
Q["12"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — septum หนา 5 mm ขรุขระ enhance ตรงเกณฑ์ III สไลด์หน้า 8 และลายมือ \"treat เหมือน CA\" กับ \"50:50\" · สไลด์สอน III–IV ผ่าตัดทุกราย ส่วน EAU RCC 2025 เพิ่ม active surveillance (weak) สำหรับ III ซึ่งก็ยังเริ่มจากส่งปรึกษา urology"
Q["12"]["variants"]=["ชาย 86 ปี หัวใจล้มเหลวรุนแรง Bosniak III 2.5 cm → active surveillance หลังคุยกับผู้ป่วย แทนผ่าตัด", "partial nephrectomy ของ Bosniak III แล้วซีสต์แตกในช่องท้อง → ดูดล้างให้หมด บันทึกไว้เพราะเสี่ยง peritoneal seeding", "MRI พบผนังซีสต์ขรุขระเป็นปุ่มนูนขอบป้าน 2 mm ที่ enhance → Bosniak III แม้ผนังส่วนอื่นบาง", "septum หนา 5 mm แต่ไม่ enhance ทั้ง CT และ MRI → ไม่เข้า III เพราะเกณฑ์ต้อง enhancing"]
Q["12"]["wrong"]["A"]="ปล่อยกลับเป็นแนวทางของ Bosniak I (simple cyst มะเร็งแทบ 0%) — septum หนาขรุขระที่ enhance คือเนื้อเยื่อมีชีวิตที่อาจเป็นมะเร็ง · จะถูกถ้าหญิง 54 ปีซีสต์ไต 4 cm ผนังบางเรียบ ไม่มี septa/calcification 5 HU ไม่ enhance"
Q["12"]["wrong"]["B"]="เจาะดูดใช้ระบายซีสต์ที่ก่ออาการหรือติดเชื้อ ไม่ใช่วินิจฉัยมะเร็งในซีสต์ซับซ้อนเพราะ cytology ไวต่ำ · จะถูกถ้าไข้สูง ปวดสีข้าง ซีสต์ไต 6 cm ผนังหนาขึ้นมี debris ไม่ดีขึ้นหลังยาปฏิชีวนะ 72 ชม. (infected cyst)"
Q["12"]["wrong"]["D"]="CT ที่ 6, 12 เดือนแล้วรายปีถึง 5 ปีคือตารางของ Bosniak IIF — III เสี่ยงมะเร็งราวครึ่งหนึ่ง ติดตามเองไม่พอ · จะถูกถ้าซีสต์ไต 4 cm มี septa บางเรียบ ≤2 mm 5 เส้น enhance ไม่มีส่วนหนาหรือ nodule"
Q["12"]["wrong"]["E"]="Ethanol sclerotherapy ทำลายเยื่อบุซีสต์ benign ที่ก่ออาการเพื่อลดการกลับเป็นซ้ำ — ห้ามใช้กับซีสต์ที่อาจเป็นมะเร็ง · จะถูกถ้า simple cyst 8 cm ปวด เจาะดูดแล้วหายแต่กลับมา ฉีดสีไม่ต่อ collecting system ไม่อยากผ่าตัด"
Q["13"]["interp"]="CT ไม่ฉีดสีพบก้อนไตเนื้อเดียวกัน ผนังบางเรียบ <b>78 HU (≥70)</b> = Bosniak II ชนิด hyperattenuating → ถามว่าต้องทำอะไรต่อ · หลัก: Bosniak II benign ไม่ต้องติดตาม"
Q["13"]["why"]="Bosniak 2019 ขยาย class <b>II</b> ให้รวมก้อนที่บอกได้จาก CT ครั้งเดียวว่า benign หนึ่งในนั้นคือก้อน<b>เนื้อเดียวกันและ ≥70 HU บน CT ไม่ฉีดสี</b> — คือ<b>ซีสต์ที่มีเลือดหรือโปรตีนสูง</b> เพราะ RCC แทบไม่ทึบถึง 70 HU แบบสม่ำเสมอก่อนฉีดสี · กลุ่ม II อื่น: septa บาง 1–3 เส้น · −9 ถึง 20 HU บน CT ไม่ฉีดสี · 21–30 HU ใน portal venous phase · เล็กเกินจะวัด · ทุกชนิดผนังบางเรียบ ≤2 mm · จัดการคือ<b>ไม่ต้องตรวจเพิ่มหรือติดตาม</b> · ข้อระวัง: ถ้าทึบ <b>21–69 HU</b> บน CT ไม่ฉีดสี = indeterminate ต้องทำ renal mass protocol CT หรือ MRI ต่อ · สไลด์หน้า 8 ตาราง II ชนิดที่ 2 <b>\"Homogeneous hyperattenuating (≥ 70 HU) masses at noncontrast CT\"</b> ลายมือ <b>\"benign\"</b> และหน้า 9 Bosniak II <b>\"requiring no follow-up\"</b>"
Q["13"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ครบเกณฑ์ Bosniak II ชนิด hyperattenuating ≥70 HU ตามตารางสไลด์หน้า 8 และ Table 4 หน้า 9 ที่ไฮไลต์ no follow-up · ACR และ EAU RCC 2025 อ้าง Bosniak 2019 ไม่มีจุดขัด · ข้อจำกัดคือใช้ได้เมื่อก้อนเนื้อเดียวกันจริงและวัดได้ชัด"
Q["13"]["variants"]=["CT portal venous phase ก้อนไต 2 cm เนื้อเดียวกัน 25 HU ผนังบาง → Bosniak II ไม่ต้องติดตาม", "ก้อนไต 8 mm ความทึบต่ำ เล็กเกินวัด HU → Bosniak II (too small to characterize) ไม่ต้องติดตาม", "MRI ก้อนไตเนื้อเดียวกันสว่างมากบน T1 ราว 2.5 เท่าของเนื้อไต → Bosniak II ชนิด MRI (hemorrhagic cyst)", "ก้อนไต 15 HU ก่อนฉีดสี 18 HU หลังฉีด → enhance น้อยกว่า 10 HU = ซีสต์ ไม่ต้องติดตาม"]
Q["13"]["wrong"]["A"]="Renal mass protocol CT ใช้ตัดสินก้อนที่ CT ไม่ฉีดสีแล้วยังแยกน้ำ/เนื้อไม่ได้ — ก้อน ≥70 HU เนื้อเดียวกันจัดเป็น II ได้เลย · จะถูกถ้าชาย 47 ปี CT ไม่ฉีดสีพบก้อนไต 1.5 cm เนื้อเดียวกัน 40 HU (ช่วง 21–69 HU)"
Q["13"]["wrong"]["B"]="Core biopsy ใช้กับ solid renal mass ที่ผลจะเปลี่ยนการรักษา เช่นก่อน ablation หรือ surveillance — ก้อน benign ไม่ต้องเจาะ · จะถูกถ้าชาย 78 ปีโรคร่วมมาก มี solid enhancing mass 2.5 cm วางแผน thermal ablation"
Q["14"]["interp"]="US พบก้อนกลม <b>anechoic</b> ขอบเรียบ ผนังบาง posterior acoustic enhancement ไม่มี septa/calcification/solid/flow ในชายสูงอายุ = <b>simple renal cyst</b> → ถามขั้นต่อไป · หลัก: เสี่ยงมะเร็ง ~0% ไม่ต้องตรวจเพิ่ม"
Q["14"]["why"]="Simple renal cyst พบบ่อยและเพิ่มตามอายุ (อายุเกิน 50 ปีพบราวหนึ่งในสี่ถึงครึ่งหนึ่ง) · บน <b>ultrasound</b> ถ้าครบ 4 ข้อ — <b>anechoic</b> · <b>ขอบเรียบคม ผนังบาง</b> · <b>posterior acoustic enhancement</b> · ไม่มี septa หนา calcification ส่วน solid หรือ flow — วินิจฉัยได้เลยโดยไม่ต้อง CT เพราะเท่ากับ <b>Bosniak I</b> ซึ่ง<b>ความเสี่ยงมะเร็งราว 0%</b> · จึง<b>ไม่ต้อง CT ไม่ต้องติดตาม ไม่ต้องรักษา</b> ถ้าไม่มีอาการ · ส่ง CT/MRI renal mass protocol เมื่อไม่ simple เช่น septa หนา ผนังหนา calcification ก้อนเนื้อ หรือ flow ใน septum · รักษาเฉพาะเมื่อมีอาการจากก้อนใหญ่ · สไลด์หน้า 10 <b>\"Hair-line thin wall, water attenuation, no septa &amp; calcification &amp; solid component\"</b> ลายมือบนภาพ USG <b>\"ใส ๆ, ก้อนไม่ใหญ่\"</b> และในซีสต์ <b>\"0% CA risk\"</b>"
Q["14"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — US ครบเกณฑ์ simple cyst ตรงสไลด์หน้า 10 และลายมือ 0% CA risk · ACR 2018 และ Bosniak 2019 ยอมรับว่าซีสต์ที่ US ยืนยันว่า simple ไม่ต้องตรวจต่อ · Bosniak จัดจาก CT/MRI สไลด์ใช้ US ประกอบ ใช้ได้เมื่อภาพชัดครบเกณฑ์"
Q["14"]["variants"]=["US ซีสต์ไต 2 cm มี calcification หนาเป็นก้อนที่ผนัง → ไม่ simple ส่ง CT renal mass protocol", "หญิง 30 ปี ไตสองข้างโตมีซีสต์หลายสิบอัน มารดาฟอกไต → ADPKD ไม่ใช่ simple cyst", "ซีสต์ไต 12 cm กด renal pelvis มี hydronephrosis ปวดสีข้าง → simple cyst ที่มีอาการ พิจารณารักษา", "parapelvic cyst ดูคล้าย hydronephrosis บน US → CT excretory phase แยกว่าไม่ต่อ collecting system"]
Q["14"]["wrong"]["A"]="Renal mass protocol CT ใช้จัด Bosniak เมื่อ US เห็นลักษณะไม่ simple — simple cyst ชัดบน US ไม่ต้องเพิ่มรังสีและสารทึบรังสี · จะถูกถ้าชาย 66 ปี US พบก้อนไต 3 cm มี septa หนาหลายเส้นและ Doppler flow ใน septum"
Q["14"]["wrong"]["B"]="Laparoscopic unroofing รักษาซีสต์ benign ขนาดใหญ่ที่ก่ออาการ recurrence ต่ำสุด — ซีสต์ 3 cm ไม่มีอาการไม่ต้องรักษา · จะถูกถ้าหญิง 45 ปี simple cyst 10 cm ปวดสีข้างเรื้อรัง ไม่พบสาเหตุอื่น เคยเจาะดูดแล้วกลับมาใหม่"
Q["14"]["wrong"]["D"]="Urine cytology และ cystoscopy ใช้หาสาเหตุ hematuria โดยเฉพาะ urothelial cancer — UA ปกติไม่มีเลือดในปัสสาวะ · จะถูกถ้าชาย 66 ปีสูบบุหรี่ 40 pack-years ปัสสาวะเป็นเลือดสด ไม่ปวด CT urography ไม่พบก้อนในไตหรือท่อไต"
Q["14"]["wrong"]["E"]="Genetic testing ช่วยวินิจฉัย ADPKD เมื่อภาพกำกวม เช่นผู้บริจาคไตอายุน้อยที่มีประวัติครอบครัว — ซีสต์เดียวในผู้สูงอายุคือ simple cyst · จะถูกถ้าชาย 25 ปีจะบริจาคไตให้พี่ชายที่ฟอกไตจาก ADPKD และ US พบซีสต์ไตเพียง 1 อัน"
Q["15"]["opinion"]="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 10 ระบุว่า simple cyst มีของเหลว transudate-like clear/straw-colored และก้อน 10 HU ผนังบางไม่ enhance เข้า Bosniak I (−9 ถึง 20 HU) · ไม่ขัด guideline ปัจจุบัน แต่ในเวชปฏิบัติไม่เจาะ simple cyst ที่ไม่มีอาการ"
Q["15"]["wrong"]["A"]="น้ำขุ่นมี neutrophil คือหนองจาก infected cyst หรือ abscess ซึ่ง CT ทึบกว่าน้ำ ผนังหนา enhance มักมีไข้ — ไม่ใช่ 10 HU ผนังบาง · จะถูกถ้าหญิงเบาหวานไข้สูง ปวดสีข้าง CT พบก้อนน้ำผนังหนา enhance มี stranding รอบไต แล้วเจาะระบาย"
Q["15"]["wrong"]["C"]="เลือดเก่ามี hemosiderin-laden macrophage คือ hemorrhagic cyst ซึ่ง CT ไม่ฉีดสีทึบ ≥70 HU (Bosniak II) ไม่ใช่ 10 HU · จะถูกถ้าซีสต์ไต CT ไม่ฉีดสี 80 HU เนื้อเดียวกันผนังบาง หลังปวดสีข้างเฉียบพลัน แล้วเจาะดูดบรรเทาอาการ"
Q["15"]["wrong"]["D"]="ปัสสาวะที่ creatinine สูงกว่าเลือดหลายเท่าพบใน urinoma หรือ calyceal diverticulum ที่ต่อ collecting system · จะถูกถ้าหลัง blunt renal trauma มีก้อนน้ำรอบไตที่ excretory phase เห็นสารทึบรังสีรั่วเข้า แล้วเจาะส่งตรวจ"
Q["15"]["wrong"]["E"]="น้ำปนเลือดมีเซลล์มะเร็งคือ cystic RCC ที่มี septa หนาหรือ solid enhance (Bosniak III–IV) — ไม่ใช่ซีสต์ผนังบางไม่ enhance · จะถูกถ้าซีสต์ไตมี enhancing nodule 1.5 cm ที่ผ่าตัดแล้วน้ำในซีสต์ปนเลือด cytology พบ clear cell RCC"
Q["16"]["why"]="Simple cyst รักษา<b>เฉพาะเมื่อมีอาการ</b> (ปวดจาก capsule ยืด กด collecting system จน hydronephrosis หรือ segmental ischemia ทำให้ความดันสูง) · ทางเลือกเรียงจากน้อยไปมาก: <b>aspiration</b> อย่างเดียว — เยื่อบุยังสร้างน้ำต่อ จึงกลับมาเป็นซ้ำสูง ใช้ทดสอบว่าอาการมาจากซีสต์จริงหรือไม่ · <b>aspiration + sclerotherapy</b> (เช่น ethanol 95%) ทำลายเยื่อบุ ลด recurrence ต้องฉีดสีตรวจก่อนว่าไม่ต่อ collecting system · <b>laparoscopic unroofing (decortication)</b> ตัดผนังซีสต์ส่วนที่ยื่นนอกไต ส่งตรวจพยาธิ จี้ฐาน แล้วอุดด้วยไขมันรอบไตหรือ omentum — <b>สำเร็จเกิน 90% recurrence ต่ำที่สุด</b> เหมาะกับซีสต์ exophytic · ไม่ตัดไตทิ้งเพราะเป็นโรค benign · สไลด์หน้า 11 <b>\"Unroof renal cyst\"</b> ลายมือ <b>\"laparo\"</b> และ <b>\"↳ เจาะส่วน superficial แล้วเอาพวก omentum มาอุดรู\"</b>"
Q["16"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 11 วางดาวแดงที่ Unroof renal cyst พร้อมลายมือ laparo และวิธีอุดด้วย omentum · Campbell-Walsh-Wein 13e ให้ laparoscopic decortication สำเร็จสูงสุด recurrence ต่ำสุด sclerotherapy สำเร็จน้อยกว่า · ไม่ขัดกับปัจจุบัน"
Q["16"]["variants"]=["ซีสต์ปวดอยู่ลึกติด renal sinus (parapelvic) → unroofing เสี่ยงบาดเจ็บ collecting system ต้องใช้ผู้เชี่ยวชาญ", "ระหว่าง unroofing พบปุ่มเนื้อในผนังซีสต์ → ส่ง frozen section ก่อนจบการผ่าตัด", "ความดันสูงขึ้นใหม่ ซีสต์ใหญ่กดเนื้อไตจนขาดเลือด (renin สูง) → รักษาซีสต์แล้วความดันอาจลดลง", "ก่อนฉีด ethanol ฉีดสีเข้าซีสต์พบรั่วเข้า calyx → ห้ามฉีด sclerosant เปลี่ยนเป็น unroofing"]
Q["16"]["wrong"]["A"]="เจาะดูดอย่างเดียวบรรเทาเร็ว แต่เยื่อบุยังสร้างน้ำจนซีสต์กลับมาบ่อย · จะถูกถ้าหญิง 45 ปี simple cyst 9 cm ที่ไม่แน่ใจว่าปวดจากซีสต์หรือจากหลัง จึงเจาะดูดทดสอบก่อนตัดสินใจผ่าตัด"
Q["16"]["wrong"]["B"]="เฝ้าดูและยาแก้ปวดใช้กับซีสต์ที่ไม่มีอาการหรืออาการน้อย — ราย&#8203;นี้ปวดเรื้อรังจนกระทบงาน 8 เดือน · จะถูกถ้าหญิง 45 ปี CT พบ simple cyst 9 cm โดยบังเอิญ ไม่มีอาการ ไม่มี hydronephrosis ไตทำงานปกติ"
Q["16"]["wrong"]["C"]="Sclerotherapy หลังเจาะดูดลด recurrence เทียบกับเจาะอย่างเดียว แต่ยังกลับมาบ่อยกว่า unroofing · จะถูกถ้าชาย 80 ปีหัวใจล้มเหลวรุนแรง ดมยาสลบไม่ได้ มี simple cyst 8 cm ปวด ฉีดสีแล้วซีสต์ไม่ต่อ collecting system"
Q["16"]["wrong"]["D"]="Radical nephrectomy เป็นการรักษามะเร็งไตก้อนใหญ่ที่ทำ partial ไม่ได้ — ตัดไตทั้งข้างเพราะซีสต์ benign เสียเนื้อไตโดยไม่จำเป็น · จะถูกถ้าชาย 60 ปีแข็งแรงมีก้อน solid enhancing 9 cm กลางไตชิดขั้วไต ไม่แพร่กระจาย"
Q["17"]["why"]="ผนังด้านในของ simple cyst เป็น<b>เยื่อบุชั้นเดียวที่ยังสร้าง/ซึมของเหลว</b>ต่อเนื่อง การเจาะดูดเอาน้ำออกแต่<b>ไม่ได้กำจัดเยื่อบุ</b> ซีสต์จึงกลับมาเต็มใหม่บ่อย (recurrence ราวหนึ่งในสามจนเกินครึ่ง) — เป็น<b>ธรรมชาติที่คาดได้</b> ไม่ได้แปลว่ามีมะเร็งซ่อน ถ้าภาพยังเป็น Bosniak I · ขั้นถัดไปที่ไม่ต้องผ่าตัดคือ <b>aspiration + sclerotherapy</b>: เจาะ ฉีดสีดูว่า<b>ไม่ต่อกับ collecting system</b> แล้วฉีด <b>ethanol 95%</b> (ราว 10–25% ของน้ำที่ดูดออก) คาไว้ราว 20 นาทีแล้วดูดออก — ลด recurrence ได้ชัด · ถ้ายังกลับมาหรือต้องการครั้งเดียวจบ → <b>laparoscopic unroofing</b> · ถ้าผนังหนาหรือมีปุ่มต้องจัด Bosniak ใหม่ · สไลด์หน้า 11 ลายมือท้าย Aspiration <b>\"เดี๋ยวก็เป็นซ้ำ\"</b> และ bullet ถัดมา <b>\"Sclerosing therapy\"</b>"
Q["17"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือ \"เดี๋ยวก็เป็นซ้ำ\" สไลด์หน้า 11 คือเหตุผล และ Sclerosing therapy เป็นขั้นถัดไป · Campbell-Walsh-Wein 13e ให้ sclerotherapy ลด recurrence และ unroofing ดีที่สุด · ตัวเลข recurrence ในงานวิจัยกว้างมาก จึงไม่ใช้ตัดสิน"
Q["17"]["wrong"]["A"]="มะเร็งที่ซ่อนต้องมีหลักฐานบนภาพ เช่นผนังหนา ≥4 mm หรือ nodule enhance — simple cyst กลับมาหลังเจาะเป็นเรื่องปกติ · จะถูกถ้าซีสต์ไตที่ CT ใหม่พบ enhancing solid component 5 cm ลุกลามเข้า renal hilum ทำ partial ไม่ได้ ไตอีกข้างปกติ"
Q["17"]["wrong"]["B"]="ยาปฏิชีวนะที่เข้าซีสต์ได้ (เช่น fluoroquinolone) ใช้กับ infected cyst — ไม่มีไข้หรือหลักฐานติดเชื้อ · จะถูกถ้าหญิง 50 ปีหลังเจาะซีสต์ไต 2 สัปดาห์มีไข้ ปวดสีข้าง ซีสต์กลับมา 3 cm ผนังหนา enhance มีตะกอน ไข้ลงใน 48 ชม.หลังให้ยา"
Q["17"]["wrong"]["C"]="Urinoma คือปัสสาวะรั่วนอก collecting system หลังบาดเจ็บ/หัตถการ ใส่ ureteric stent — simple cyst ไม่ต่อทางเดินปัสสาวะ · จะถูกถ้าหลังเจาะซีสต์ข้าง renal pelvis มีก้อนน้ำใน 1 สัปดาห์ excretory phase เห็นสารทึบรังสีรั่วเข้าก้อน"
Q["17"]["wrong"]["E"]="Tolvaptan (V2 antagonist) ชะลอการโตของซีสต์และไตเสื่อมใน ADPKD ที่เสี่ยงเสื่อมเร็ว — ไม่ใช้กับ simple cyst เดี่ยว · จะถูกถ้าชาย 35 ปีซีสต์ไตกลับมาหลังเจาะ ตรวจพบไตโตสองข้างซีสต์นับไม่ถ้วน แม่ฟอกไต Mayo class 1D"
Q["18"]["why"]="ตัวตัดสิน <b>Bosniak IV</b> คือ<b>enhancing nodule</b> — นิยาม 2019: ปุ่มนูนขอบป้าน<b>กว้าง/สูง ≥4 mm</b> หรือปุ่มนูน<b>ขอบแหลม (acute margin) ขนาดใดก็ได้</b> ที่ enhance · ถ้าเป็นแค่ผนัง/septa หนา ≥4 mm หรือปุ่มขอบป้าน ≤3 mm = III · เนื้อที่ enhance คือเนื้องอกมีเลือดเลี้ยง ไม่ใช่ลิ่มเลือดหรือ debris (ซึ่งไม่ enhance) · ก้อน IV ส่วนใหญ่เป็น <b>cystic RCC</b> <b>โอกาสมะเร็งราว 75–90%</b> ที่เหลือเป็น benign เช่น mixed epithelial and stromal tumor · ปรึกษา urology ดูแลเหมือน localized RCC · nodule 1.2 cm ขอบป้าน enhance 53 HU = IV ชัดเจน · สไลด์หน้า 12 <b>\"Category IV (cystic RCC) · Soft tissue component with enhancement · Risk of malignancy 75-90%\"</b> ลายมือ <b>\"มี solid component\"</b>"
Q["18"]["wrong"]["B"]="Bosniak III คือผนัง/septa หนา ≥4 mm หรือขรุขระที่ enhance แต่ไม่มี nodule เสี่ยงมะเร็งราวครึ่งหนึ่ง — nodule 1.2 cm ทำให้เป็น IV · จะถูกถ้าชาย 61 ปีซีสต์ไต 5 cm ผนังหลังหนาเรียบ 5 mm ที่ enhance ไม่มีปุ่มนูนหรือ nodule"
Q["19"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 12 ไฮไลต์ Surgical excision สำหรับ Category IV · EAU RCC 2025 ให้ดูแล Bosniak IV เหมือน localized RCC และ partial nephrectomy เป็นมาตรฐานของ T1 · สไลด์ไม่ระบุชนิดการผ่าตัด คำว่า preferably partial มาจาก guideline"
Q["19"]["variants"]=["Bosniak IV 3 cm ในผู้มีไตข้างเดียว → partial nephrectomy เพื่อเลี่ยงการฟอกไต", "Bosniak IV 2.5 cm ชาย 82 ปีโรคร่วมมาก ไม่อยากผ่าตัด → biopsy ส่วน solid แล้วพิจารณา ablation หรือ surveillance", "Bosniak IV 9 cm กลางไตกินถึง renal sinus ผู้ป่วย fit → radical nephrectomy", "พยาธิหลังผ่าตัด Bosniak IV เป็น multilocular cystic renal neoplasm of low malignant potential → พยากรณ์ดีมาก"]
Q["19"]["wrong"]["A"]="Active surveillance ใช้กับ small renal mass ในผู้สูงอายุหรือโรคร่วมมาก หรือเป็นทางเลือกใน Bosniak III — ไม่ใช่ IV ในคนแข็งแรงอายุ 57 ปี · จะถูกถ้าชาย 84 ปีหัวใจล้มเหลวรุนแรงและ COPD ระยะท้าย มีก้อนไต cT1a 2 cm โดยบังเอิญ"
Q["19"]["wrong"]["C"]="เจาะดูดและฉีด ethanol ใช้กับ simple cyst ที่มีอาการ — ห้ามทำกับก้อนที่น่าจะเป็นมะเร็งเพราะไม่กำจัดเนื้องอกและเสี่ยงกระจาย · จะถูกถ้าชาย 75 ปีดมยาสลบไม่ได้ simple cyst 9 cm ปวด เจาะแล้วกลับมา ซีสต์ไม่ต่อ collecting system"
Q["20"]["why"]="<b>Angiomyolipoma (AML)</b> เป็น<b>เนื้องอก benign</b> ที่พบบ่อยที่สุดของไตที่เป็น solid ชื่อบอกองค์ประกอบครบ: <b>Angio</b> = หลอดเลือดผนังหนา (dysmorphic โป่งพองและแตกง่าย) · <b>myo</b> = smooth muscle · <b>lipoma</b> = mature adipocyte · จัดอยู่ในกลุ่ม <b>PEComa</b> ย้อม <b>HMB-45/ Melan-A</b> ร่วมกับ SMA บวก ช่วยแยกจาก sarcoma · พบใน<b>หญิง</b>มากกว่า (โตเร็วขึ้นช่วงตั้งครรภ์) ราว 80% เป็น sporadic ก้อนเดี่ยว อีกส่วนสัมพันธ์ <b>tuberous sclerosis complex</b> (หลายก้อนสองข้าง อายุน้อย) · ความสำคัญทางคลินิกคือ<b>เลือดออกเอง</b>เข้า retroperitoneum (Wunderlich syndrome) · <b>epithelioid AML</b> พบน้อยแต่อาจเป็นมะเร็ง · บนภาพหาไขมันในก้อนเพื่อวินิจฉัย · สไลด์หน้า 13 <b>\"Angiomyolipoma (AML) · BENIGN TUMOR\"</b> ลายมือ Angio <b>\"เส้นเลือด\"</b> · myo <b>\"muscle\"</b> · lipom <b>\"ไขมัน\"</b>"
Q["20"]["opinion"]="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 13 ใช้รูป H&amp;E มี smooth muscle ไขมัน หลอดเลือดผนังหนา พร้อมลายมือแปลชื่อ · WHO 2022 จัด AML เป็นกลุ่ม PEComa สอดคล้องกัน · สไลด์เขียนเพียง BENIGN TUMOR ไม่กล่าวถึง epithelioid AML ที่อาจเป็นมะเร็ง"
Q["20"]["variants"]=["เด็ก 12 ปีชักและ facial angiofibroma US พบก้อนไขมันในไตสองข้างหลายก้อน → AML ใน tuberous sclerosis complex", "AML ปวดสีข้างเฉียบพลัน ความดันต่ำ CT มีเลือดรอบไต → Wunderlich syndrome ทำ selective angioembolization", "ชิ้นเนื้อเป็นเซลล์ epithelioid HMB-45 บวก มี atypia/necrosis แทบไม่มีไขมัน → epithelioid AML ติดตามเหมือนมะเร็ง", "ก้อนไขมันมีรอยแหว่งของเนื้อไตและหลอดเลือดใหญ่เข้าก้อน → exophytic AML ไม่ใช่ liposarcoma"]
Q["20"]["wrong"]["B"]="Clear cell RCC มีเซลล์ cytoplasm ใสในเครือข่ายหลอดเลือดฝอยบาง (chicken-wire) ก้อนสีเหลืองทอง ไม่มี adipocyte จริงหรือหลอดเลือดผนังหนา · จะถูกถ้าชาย 60 ปีผ่าตัดก้อนไตสีเหลืองทอง กล้องพบเซลล์ใสในเครือข่ายหลอดเลือดฝอยบาง"
Q["20"]["wrong"]["C"]="Oncocytoma เป็นเนื้องอก benign สีน้ำตาลเข้ม (mahogany) มัก central scar เซลล์ cytoplasm แดงเม็ดละเอียดจาก mitochondria · จะถูกถ้าชาย 65 ปีผ่าตัดก้อนไตสีน้ำตาลเข้มมี central scar กล้องพบเซลล์ eosinophilic granular เรียงเป็นรัง"
Q["20"]["wrong"]["D"]="Liposarcoma ของ retroperitoneum ดันไต (เนื้อไตไม่แหว่ง) ไม่มีหลอดเลือดผนังหนาผิดปกติ ย้อม MDM2 บวก · จะถูกถ้าชาย 60 ปีก้อนไขมันใหญ่ใน retroperitoneum ดันไตไปด้านหน้า เนื้อไตไม่แหว่ง ชิ้นเนื้อพบ lipoblast และ MDM2 amplification"
Q["20"]["wrong"]["E"]="Renal leiomyoma เป็นเนื้องอก benign ของกล้ามเนื้อเรียบ มักเกิดที่ renal capsule มีแต่ spindle cell ไม่มีไขมันหรือหลอดเลือดผนังหนา · จะถูกถ้าหญิง 40 ปีผ่าตัดก้อนเล็กใต้ capsule ไต ชิ้นเนื้อพบ spindle cell ล้วน desmin บวก HMB-45 ลบ"
save(Q, OUT)
