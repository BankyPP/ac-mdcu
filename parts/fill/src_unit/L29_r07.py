import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r07.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G_BA="""Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia; Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47"""
G_NASP="""NASPGHAN/ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168)"""

# ---------- 61 ----------
mk(Q, 61, [26],
stem="""A 6-week-old girl with jaundice and pale stools has a sonographic echogenic triangle above the portal bifurcation. What is it?""",
opts=["Dilated common bile duct filled with sludge",
"Fibrous ductal remnant at the porta hepatis",
"Periportal lymph node enlargement from infection",
"Thickened wall of a contracted gallbladder",
"Enlarged hepatic artery at the liver hilum"],
interp="""ทารก 6 สัปดาห์ เหลือง อุจจาระซีด US พบ echogenic triangle เหนือจุดแยก portal vein → ถามว่าคือโครงสร้างอะไร ต้องรู้ว่า triangular cord sign คือพังผืดของท่อน้ำดีที่ตันอยู่ที่ porta hepatis""",
why="""Triangular cord sign คือ<b>ก้อนเนื้อเยื่อ echogenic รูปสามเหลี่ยมหรือแท่ง</b>ที่อยู่<b>เหนือ (cranial) จุดแยกของ portal vein</b> ซึ่งก็คือ<b>พังผืด (fibrous cone) ของท่อน้ำดีนอกตับที่อุดตันที่ porta hepatis</b> — ตำแหน่งเดียวกับที่ศัลยแพทย์เลาะตัดออกตอนทำ Kasai · วัดความหนาที่ผนังหน้าของ right portal vein เกณฑ์ <b>≥3–4 mm</b> = บวก · meta-analysis 2017 รวม <b>sensitivity ~85% specificity ~97%</b> → ผลบวกทำให้สงสัย BA สูงจนผังที่แปะในไฟล์ 79 ส่ง <b>IOC ได้ทันที</b> แต่ผลลบตัด BA ไม่ได้ เพราะไวไม่ถึง 100% และขึ้นกับผู้ตรวจ · ใช้ร่วมกับ sign อื่น: GB ghost triad, hepatic artery โต (&gt;1.5 mm), hepatic subcapsular flow, มองไม่เห็น CBD · ใน BA ท่อ<b>ไม่ขยาย</b>เพราะตันเป็นพังผืด ต่างจาก choledochal cyst ที่ท่อโป่ง · สไลด์หน้า 26 ลายมือไฟล์ 78 <b>"sign ของ fibrous band ใต้ porta hepatis"</b>""",
wrong={
"A":"""CBD ขยายมีตะกอนพบใน inspissated bile หรือ choledochal cyst — เป็นท่อมีตะกอนข้างใน ไม่ใช่ก้อนพังผืดทึบเหนือ portal bifurcation · จะถูกถ้าทารก 5 สัปดาห์หลัง hemolysis เหลือง conjugated US เห็นท่อร่วมโป่งมีตะกอน echogenic ภายใน""",
"C":"""Periportal lymph node โตจาก hepatitis เป็นก้อนรูปไข่ hypoechoic มี fatty hilum ไม่ใช่ echogenic triangle ติด portal bifurcation · จะถูกถ้าเด็ก 4 ปีเหลืองจาก hepatitis A US เห็นก้อนรูปไข่ hypoechoic หลายก้อนรอบ porta hepatis""",
"D":"""GB ที่เพิ่งหดตัวหลังกินนมผนังหนาเป็นชั้น แต่อยู่ใน GB fossa ไม่ใช่เหนือ portal bifurcation และขยายกลับเมื่องดนม · จะถูกถ้าทารก 2 เดือนดูดนมก่อนตรวจ US เห็นโครงสร้างผนังหนาหลายชั้นใน GB fossa ตรวจซ้ำหลังงดนม 4 ชม. เป็น GB ปกติ""",
"E":"""Hepatic artery โต (&gt;1.5 mm) เป็น sign ของ BA จริง แต่ Doppler เห็น arterial flow ไม่ใช่ก้อนพังผืดสามเหลี่ยมที่ไม่มี flow · จะถูกถ้าทารก 7 สัปดาห์อุจจาระซีด Doppler พบท่อกลม 2 mm ข้าง portal vein มี pulsatile arterial flow"""},
trap="""เห็น 'สามเหลี่ยม' ที่ขั้วตับแล้วนึกว่าเป็นท่อหรือหลอดเลือดที่โต — ใน BA ท่อ 'ไม่ขยาย' เพราะตันเป็นพังผืด สิ่งที่เห็นคือเนื้อเยื่อทึบไม่มี flow · ท่อโป่ง = cyst/ sludge · มี flow = artery""",
summary=[
"""Triangular cord sign = <b>fibrous remnant ของท่อน้ำดีที่ porta hepatis</b> เห็นเป็น echogenic triangle เหนือ portal bifurcation""",
"""เกณฑ์: ความหนาผนังหน้า right portal vein <b>≥3–4 mm</b> · sens ~85% spec ~97% (meta-analysis 2017)""",
"""บวก → สงสัย BA สูง → <b>IOC</b> ได้เลย (ผังที่แปะในไฟล์ 79) · ลบ → ยังตัด BA ไม่ได้""",
"""US signs อื่นของ BA: GB ghost triad · hepatic artery &gt;1.5 mm · subcapsular flow · มองไม่เห็น CBD""",
"""US ใน cholestatic infant ยังใช้หา choledochal cyst → definitive surgery (ท่อโป่ง ไม่ใช่ตัน)""",
"""ตรวจหลังงดนม ~4 ชม. ให้ GB ขยายเต็มที่ก่อนแปลผล"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลายมือไฟล์ 78 และ 79 ตรงกันว่าเป็น fibrous band ที่ porta hepatis ตรง Holcomb and Ashcraft 7e (2020) · ลายมือไฟล์ 79 ต่อท้าย ghost triad ด้วย 'prominent hepatic a.' ซึ่งเป็น sign แยก ไม่อยู่ใน triad (Tan Kendrick 2003)""",
mnemonic="""<b>'Triangle = Tissue ไม่ใช่ Tube'</b> — สามเหลี่ยมคือพังผืด ไม่ใช่ท่อหรือหลอดเลือด""",
guide=G_BA+"""; Diagnostic Performance of Sonographic Features in Patients With Biliary Atresia: A Systematic Review and Meta-analysis (2017)""",
variants=[
"""ทารก 8 สัปดาห์อุจจาระซีด US เห็น triangular cord หนา 5 mm แม้ GB ยาวปกติ → IOC เลย ไม่รอ DISIDA""",
"""ทารก 5 สัปดาห์เหลือง US พบท่อน้ำดีร่วมโป่งรูปกระสวย → choledochal cyst → cyst excision + Roux-en-Y HJ""",
"""ทารก 42 วัน US ไม่เห็น triangular cord แต่อุจจาระซีดตลอด → อายุ &lt;60 วัน ทำ DISIDA ตามผังก่อนตัดสินใจ IOC""",
"""ทารก 7 สัปดาห์ Doppler เห็น hepatic subcapsular flow → sign เสริมของ BA ใช้ร่วมกับ triangular cord ไม่ใช้เดี่ยว"""])

# ---------- 62 ----------
mk(Q, 62, [26],
stem="""A 7-week-old boy, born at term and exclusively breastfed, has had jaundice since 3 weeks of age. His stools are pale yellow. Total bilirubin is 8.6 mg/dL with direct bilirubin 4.2 mg/dL. After a 4-hour fast, ultrasonography shows a 3-cm gallbladder with a smooth, complete echogenic mucosal lining that decreases markedly in size 30 minutes after a feed. No biliary dilatation or triangular cord sign is seen. Which interpretation is most appropriate?""",
opts=["The findings are typical of biliary atresia",
"A choledochal cyst is the likely cause",
"Biliary atresia is made less likely",
"Unconjugated breast milk jaundice is likely",
"Inspissated bile in the common duct is likely"],
interp="""ทารก 7 สัปดาห์ DB 4.2 mg/dL อุจจาระสีซีด US หลังงดนมเห็น GB ยาว 3 cm ผนังเรียบ หดตัวหลังกินนม ไม่มี triangular cord → ถามการแปลผล ต้องรู้ว่า GB ปกติที่หดตัวได้ทำให้ BA ไม่น่าใช่ แต่ไม่ตัดขาด""",
why="""ใน BA การอักเสบทำให้ท่อน้ำดีนอกตับตีบตันทั้งระบบ GB ซึ่งเป็นส่วนหนึ่งของท่อนอกตับจึงมัก<b>เล็ก ฝ่อ ผนังไม่เรียบ</b> ไม่มีน้ำดีไหลเข้า = <b>GB ghost triad</b> (Tan Kendrick 2003): <b>ยาว &lt;1.9 cm · mucosal lining ไม่เรียบไม่ครบ ผนังไม่ชัด · ขอบไม่เรียบเป็นลอน</b> ไว ~97% จำเพาะ ~100% เมื่อมองเห็น GB · ตรงข้าม GB <b>ยาว ≥1.9 cm ผนังเรียบ และหดตัวหลังกินนม</b> แสดงว่ามีน้ำดีไหลเข้าและ GB ทำงาน → <b>BA ไม่น่าใช่</b> แต่ไม่ตัดขาด เพราะ BA บางรายที่ท่อส่วนปลายยังเปิดอาจเห็น GB ได้ จึงยังติดตามสีอุจจาระและไล่หาสาเหตุ cholestasis อื่น · ต้อง<b>งดนม ~4 ชม.</b>ก่อนตรวจ มิฉะนั้น GB ปกติที่หดตัวจะดูเล็กเลียนแบบ BA · DB &gt;1.0 mg/dL ผิดปกติเสมอ ตัด breast milk jaundice ออก · สไลด์หน้า 26 ลายมือไฟล์ 79 <b>"ถ้า GB ปกติ มักจะไม่ใช่ biliary atresia — ก็ bile มันออกมาไม่ได้"</b>""",
wrong={
"A":"""ภาพ typical ของ BA คือ GB เล็ก &lt;1.9 cm ผนังไม่เรียบ ไม่หดตัว ร่วม triangular cord — โจทย์ให้ตรงข้าม · จะถูกถ้าทารก 7 สัปดาห์อุจจาระซีด US หลังงดนม 4 ชม. เห็น GB ยาว 1.2 cm mucosa ขาดเป็นช่วง ขอบเป็นลอน และ triangular cord หนา 4 mm""",
"B":"""Choledochal cyst เห็นท่อน้ำดีร่วมโป่งเป็นถุงหรือรูปกระสวย มักมีท่อในตับขยายร่วม — โจทย์ระบุว่าไม่มี biliary dilatation · จะถูกถ้าทารก 6 สัปดาห์เหลืองแบบ conjugated US พบถุงน้ำขนาด 3 cm ต่อกับท่อน้ำดีร่วมใต้ porta hepatis แยกจาก GB""",
"D":"""Breast milk jaundice เป็น <b>unconjugated</b> DB ปกติ อุจจาระเหลือง — โจทย์มี DB 4.2 mg/dL เกิน 1.0 จึงเป็น cholestasis · จะถูกถ้าทารก 6 สัปดาห์กินนมแม่ล้วน TB 12 mg/dL DB 0.4 mg/dL อุจจาระเหลืองทอง ปัสสาวะใส น้ำหนักขึ้นดี""",
"E":"""Inspissated bile คือน้ำดีข้นอุดท่อร่วม มักตามหลัง hemolysis, TPN หรือขาดน้ำ — US เห็นท่อขยายมีตะกอน ซึ่งโจทย์ไม่มี · จะถูกถ้าทารก 5 สัปดาห์ที่มี hemolysis จาก ABO incompatibility เหลือง conjugated US เห็นท่อร่วมขยายมีตะกอนอุดปลาย"""},
trap="""เห็นทารกเหลืองนาน + DB สูงแล้วสรุปเป็น BA ทันที หรือเห็นกินนมแม่ล้วนแล้วโทษนมแม่ — ดู DB ก่อน (&gt;1.0 ผิดปกติ) แล้วดู GB: เล็กขรุขระไม่หด = ghost triad · ยาวปกติผนังเรียบหดได้ = BA ไม่น่าใช่""",
summary=[
"""<b>GB ยาว ≥1.9 cm ผนังเรียบ หดตัวหลังกินนม → BA ไม่น่าใช่</b> แต่ไม่ตัดขาด ต้องติดตามสีอุจจาระ""",
"""<b>GB ghost triad</b>: ยาว &lt;1.9 cm · mucosal lining ไม่ครบ ผนังไม่ชัด · ขอบไม่เรียบ (sens ~97% spec ~100% · Tan Kendrick 2003)""",
"""Hepatic artery โต เป็น sign แยก ไม่อยู่ใน triad""",
"""เตรียมตรวจ: <b>งดนม ~4 ชม.</b> ก่อน US — GB ที่เพิ่งหดตัวดูเล็กเลียนแบบ BA""",
"""DB &gt;1.0 mg/dL = cholestasis ผิดปกติเสมอ ไม่ใช่ breast milk jaundice""",
"""ลายมือไฟล์ 79 หน้า 26: 'GB เล็ก, irregular wall' = BA · 'ถ้า GB ปกติ มักจะไม่ใช่ biliary atresia'"""],
opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงลายมือไฟล์ 79 และนิยาม ghost triad ของ Tan Kendrick (2003) · เลือก 'less likely' ไม่ใช่ 'excluded' เพราะ GB ปกติไม่ตัด BA ขาด · ข้อสังเกต: ลายมือไฟล์ 79 ใส่ 'prominent hepatic a.' ท้าย triad ซึ่งเป็น sign แยก""",
mnemonic="""<b>'GB อิ่ม-เรียบ-หดได้ = น้ำดีผ่าน'</b> · ghost = เล็ก-ขาด-ขรุขระ""",
guide=G_BA+"""; Tan Kendrick APA et al. Biliary atresia: making the diagnosis by the gallbladder ghost triad (Pediatr Radiol 2003); """+G_NASP,
variants=[
"""ทารก 6 สัปดาห์ทำ US ทันทีหลังดูดนม เห็น GB เล็กผนังหนา → นัดตรวจซ้ำหลังงดนม 4 ชม. ก่อนสรุปว่าเป็น ghost triad""",
"""ทารกอายุ 50 วันอุจจาระขาวซีดตลอด แม้ US เห็น GB ขนาดปกติ → ยังไล่ต่อตามผัง (อายุ &lt;60 วัน → DISIDA) เพราะ GB ปกติไม่ตัด BA ขาด""",
"""ทารก 7 สัปดาห์ US หลังงดนมไม่เห็น GB เลย → เข้าได้กับ BA สูง ส่งยืนยันด้วย IOC""",
"""ทารก 3 สัปดาห์เหลือง TB 14 mg/dL DB 0.6 mg/dL อุจจาระเหลือง → unconjugated ไม่ต้องทำ US หา BA"""])

# ---------- 63 ----------
mk(Q, 63, [26],
stem="""A 5-week-old boy with conjugated hyperbilirubinemia has hepatobiliary scintigraphy showing tracer in the small bowel. What does this indicate?""",
opts=["Biliary atresia is confirmed",
"Intraoperative cholangiography is still required",
"Neonatal hepatitis is confirmed",
"Biliary atresia is effectively excluded",
"A choledochal cyst is excluded"],
interp="""ทารก 5 สัปดาห์ conjugated hyperbilirubinemia ทำ hepatobiliary scintigraphy (DISIDA) เห็น tracer ในลำไส้เล็ก → ถามการแปลผล ต้องรู้ว่า isotope ถึงลำไส้ = ท่อน้ำดีนอกตับเปิด จึงใช้ตัด BA ออก""",
why="""DISIDA (<sup>99m</sup>Tc-iminodiacetic acid) ถูก<b>เซลล์ตับจับ (uptake) แล้วขับลงน้ำดี (excretion)</b> · ถ้าเห็น tracer <b>ในลำไส้</b> (ตามดูถึง 24 ชม.) แปลว่ามีทางเดินน้ำดีนอกตับที่เปิดอย่างน้อยบางส่วน → <b>ตัด BA ได้</b> เพราะ BA ตันทั้งระบบ · ความไวต่อ BA สูง <b>~95–99%</b> แต่<b>จำเพาะต่ำ ~70%</b> — <b>ไม่ขับ ≠ BA</b> เพราะ neonatal hepatitis รุนแรง, TPN cholestasis, Alagille ก็ขับไม่ได้ · ให้ <b>phenobarbital 5 mg/kg/วัน 3–5 วัน</b>ก่อนตรวจเพื่อเพิ่มการขับ ทำให้เสียเวลาราว 1 สัปดาห์ · ตามผังที่แปะในไฟล์ 79 ใช้เฉพาะ<b>อายุ &lt;60 วันที่ไม่พบ triangular cord</b>: isotope ถึงลำไส้ → liver biopsy/รักษาตามสาเหตุ · ไม่ถึง → IOC · NASPGHAN/ESPGHAN 2017 ไม่แนะนำทำ routine · สไลด์หน้า 26 ลายมือไฟล์ 79 <b>"ไม่ dx. BA แต่ r/o BA ได้"</b>""",
wrong={
"A":"""การยืนยัน BA ต้องเห็นว่าท่อน้ำดีส่วนต้นไม่ติดสี ซึ่ง DISIDA ทำไม่ได้ และผลในโจทย์ตรงข้าม คือ isotope ถึงลำไส้ · จะถูกถ้าทารก 7 สัปดาห์อุจจาระซีด IOC ฉีดสารทึบรังสีทาง GB แล้วไม่ขึ้น hepatic duct แม้กดท่อส่วนปลาย""",
"B":"""IOC จำเป็นเมื่อ DISIDA ไม่ขับ, อายุ &gt;60 วัน หรือพบ triangular cord — เมื่อ isotope ถึงลำไส้ ผังให้ไป liver biopsy หาสาเหตุอื่น · จะถูกถ้าทารก 6 สัปดาห์ได้ phenobarbital 5 วันแล้ว DISIDA ไม่เห็น isotope ในลำไส้ที่ 24 ชม.""",
"C":"""Isotope ถึงลำไส้บอกแค่ว่าท่อเปิด ไม่บอกสาเหตุ — ยังอาจเป็น Alagille, α1-antitrypsin deficiency หรือติดเชื้อ · จะถูกถ้าทารก 2 เดือนที่ DISIDA ขับได้ liver biopsy พบ giant cell transformation ไม่มี ductular proliferation""",
"E":"""Choledochal cyst ท่อยังเปิด isotope ขังในถุงแล้วลงลำไส้ได้ การขับจึงไม่ตัด cyst — ตัดได้ด้วย US · จะถูกถ้าทารก 5 สัปดาห์เหลืองแบบ conjugated US เห็นท่อน้ำดีร่วมและท่อในตับขนาดปกติ ไม่มีถุงน้ำใต้ตับ"""},
trap="""จำว่า 'DISIDA ใช้วินิจฉัย BA' แล้วคิดว่าผลใดก็ชี้ BA — DISIDA ไม่สมมาตร: ขับถึงลำไส้ = ตัด BA (ไวสูง) · ไม่ขับ = ยังไม่รู้ (จำเพาะต่ำ) ต้อง IOC""",
summary=[
"""<b>Isotope ถึงลำไส้ = ท่อนอกตับเปิด → ตัด BA ได้</b> · ไม่ถึง ≠ BA""",
"""DISIDA: sens ~95–99% · spec ~70% (hepatitis รุนแรงก็ไม่ขับ)""",
"""เตรียม: phenobarbital 5 mg/kg/วัน 3–5 วัน · ตามดูถึง 24 ชม.""",
"""ผังที่แปะในไฟล์ 79: ไม่พบ triangular cord + อายุ &lt;60 วัน → DISIDA · ขับ → Liver Bx · ไม่ขับ → IOC""",
"""ขับได้แต่ยังเหลือง → หา Alagille, α1-AT deficiency, ติดเชื้อ, metabolic""",
"""NASPGHAN/ESPGHAN 2017: ไม่ใช้ DISIDA เป็น routine เพราะจำเพาะต่ำและเสียเวลา"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 26 และลายมือไฟล์ 79 · ข้อสังเกต: ลายมือไฟล์ 79 'ไม่ควรทำถ้าอายุ &lt;60 วัน' ขัดกับผังที่แปะในหน้าเดียวกัน (&lt;60 วัน → DISIDA · &gt;60 วัน → IOC) ให้ยึดผัง · NASPGHAN/ESPGHAN 2017 ไม่แนะนำ DISIDA routine""",
mnemonic="""<b>'ถึงไส้ = ไม่ใช่ BA · ไม่ถึงไส้ = ยังไม่รู้'</b>""",
guide=G_NASP+"""; """+G_BA,
variants=[
"""ทารก 7 สัปดาห์ DISIDA ไม่ขับแม้ให้ phenobarbital → ยังไม่วินิจฉัย BA ส่ง IOC เพื่อยืนยัน""",
"""ทารก 6 สัปดาห์ DISIDA เห็น tracer ขังในถุงใต้ตับก่อนลงลำไส้ → นึกถึง choledochal cyst ยืนยันด้วย US""",
"""ทารก 45 วัน DISIDA ขับถึงลำไส้ แต่มีใบหน้าลักษณะเฉพาะ เสียงหัวใจ murmur กระดูกสันหลังรูปผีเสื้อ → Alagille syndrome""",
"""ทารก 80 วันอุจจาระซีด → ข้าม DISIDA ไป IOC เลย เพราะการเตรียม phenobarbital ทำให้ Kasai ช้าออกไป"""])

# ---------- 64 ----------
mk(Q, 64, [26],
stem="""A 70-day-old girl is brought for jaundice that has persisted since 2 weeks of age, with clay-colored stools and dark urine. She is feeding well, and the liver is palpable 3 cm below the right costal margin. Total bilirubin is 9.2 mg/dL, direct bilirubin 6.8 mg/dL, and GGT 480 U/L. Ultrasonography after a 4-hour fast shows no choledochal cyst, no triangular cord sign, and a gallbladder that is not well visualized. What is the most appropriate next step?""",
opts=["Hepatobiliary scintigraphy after phenobarbital priming",
"Percutaneous liver biopsy",
"Repeat ultrasonography in 2 weeks",
"Magnetic resonance cholangiopancreatography",
"Intraoperative cholangiography"],
interp="""ทารก 70 วัน conjugated hyperbilirubinemia อุจจาระสีดินเหนียว US ไม่พบ cyst ไม่พบ triangular cord → ถาม next step ต้องใช้ผัง: ไม่พบ triangular cord + อายุ &gt;60 วัน → IOC ทันที ไม่เสียเวลากับ DISIDA""",
why="""Triangular cord ไวราว 85% <b>ผลลบจึงตัด BA ไม่ได้</b> · เมื่ออายุ<b>เกิน 60 วัน</b>เวลาคือปัจจัยหลัก: ผล Kasai ดีที่สุดเมื่อทำ<b>ก่อน 60 วัน</b> และทุกสัปดาห์ที่ช้าลง ductules ที่ porta hepatis ฝ่อและ fibrosis เพิ่ม · DISIDA ต้องให้ phenobarbital 3–5 วัน + scan 24 ชม. และผลไม่ขับก็ยังต้อง IOC อยู่ดี → ผังจึงให้<b>อายุ &gt;60 วัน → IOC เลย</b> · <b>IOC = gold standard</b>: เปิดแผลเล็ก right subcostal หรือ laparoscopy ดู GB ฉีดสารทึบรังสี ถ้ายืนยัน BA และตับยังไม่แข็ง ทำ <b>Kasai ต่อในการดมยาครั้งเดียว</b> · Liver biopsy แม่นราว 90% ใช้มากในอเมริกาเหนือ/อังกฤษ แต่ไทยไม่ค่อยทำ และในผังใช้เมื่อ IOC ไม่ใช่ BA · สไลด์หน้า 26 ผังที่ผู้จดแปะในไฟล์ 79 <b>"ไม่พบ Triangular cord" → "อายุ &gt;60 วัน" → IOC</b>""",
wrong={
"A":"""DISIDA หลัง phenobarbital อยู่ในผังเฉพาะอายุ &lt;60 วัน — ที่ 70 วันเสียเวลาเพิ่มเกือบสัปดาห์ และถ้าไม่ขับก็ต้อง IOC อยู่ดี · จะถูกถ้าทารก 40 วันอุจจาระซีด DB สูง US ไม่พบ cyst ไม่พบ triangular cord และ GB ไม่ชัด""",
"B":"""Percutaneous liver biopsy แม่นราว 90% ใช้มากในอเมริกาเหนือ/อังกฤษ แต่ในผังใช้หาสาเหตุเมื่อพิสูจน์แล้วว่าไม่ใช่ BA · จะถูกถ้าทารก 6 สัปดาห์ที่ DISIDA เห็น isotope ในลำไส้แต่ยังเหลือง conjugated ต้องหาสาเหตุ cholestasis อื่น""",
"C":"""รอ US ซ้ำเท่ากับปล่อยให้อายุเลย 80 วันขณะที่ท่ออาจกำลังฝ่อ ไม่เหมาะกับอุจจาระซีด + DB สูง · จะถูกถ้าทารก 4 สัปดาห์หลังผ่าตัดลำไส้ได้ TPN เหลืองเล็กน้อยอุจจาระมีสี US พบ GB sludge เท่านั้น ลด TPN แล้วตรวจซ้ำดูตะกอน""",
"D":"""MRCP ในทารกมองท่อเล็กไม่ชัด จำเพาะต่ำต่อ BA ต้องดมยาสลบ และไม่ใช่ขั้นในผัง · ใช้ดูกายวิภาคของ choledochal cyst ได้ดี · จะถูกถ้าเด็ก 4 ปีปวดท้องเหลืองเป็นพัก ๆ US พบท่อน้ำดีร่วมโป่ง ต้องดู pancreaticobiliary maljunction ก่อนผ่าตัด"""},
trap="""ทำตามลำดับ 'US → DISIDA → IOC' โดยลืมดูอายุ หรือคิดว่าไม่มี triangular cord = ไม่ใช่ BA · จุดตัดคืออายุ 60 วัน: เกินแล้วไป IOC ทันที ผลลบของ US ไม่ช่วยตัด BA""",
summary=[
"""<b>ไม่พบ triangular cord + อายุ &gt;60 วัน → IOC ทันที</b> (ผังที่แปะในไฟล์ 79)""",
"""อายุ &lt;60 วัน → DISIDA: ขับ → Liver Bx · ไม่ขับ → IOC · พบ triangular cord → IOC ทุกอายุ""",
"""Triangular cord sens ~85% → ผลลบตัด BA ไม่ได้""",
"""IOC = gold standard + ทำ Kasai ต่อได้เลยถ้ายืนยัน BA และตับยังไม่แข็ง""",
"""Liver biopsy แม่น ~90% (อเมริกาเหนือ/อังกฤษ) · ลายมือไฟล์ 79 'Th ไม่ค่อยทำ'""",
"""BA ที่ตับแข็งชัดเจน → พิจารณาปลูกถ่ายตับแทน Kasai"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงผังที่แปะในไฟล์ 79 และหลักว่าเวลาเป็นปัจจัยหลักของผล Kasai · ลายมือไฟล์ 79 'DISIDA ไม่ควรทำถ้าอายุ &lt;60 วัน' ขัดผัง ให้ยึดผัง · NASPGHAN/ESPGHAN 2017 ใช้ liver biopsy เป็นหลักก่อน IOC ซึ่งต่างจากแนวปฏิบัติไทยที่ไป IOC""",
mnemonic="""<b>'เกิน 60 ไม่รอสแกน — ตรงไป IOC'</b>""",
guide=G_BA+"""; """+G_NASP,
variants=[
"""ทารก 45 วัน US พบ triangular cord ชัด → IOC ได้ทันทีโดยไม่ต้องรอ DISIDA""",
"""ทารก 65 วัน IOC พบ contrast ขึ้น hepatic duct และลงลำไส้ได้ดี → ไม่ใช่ BA ทำ liver biopsy หาสาเหตุต่อ""",
"""ทารก 5 เดือนอุจจาระซีด มี ascites ม้ามโต ตับแข็งชัดเจน → พิจารณา liver transplantation มากกว่า Kasai""",
"""ทารก 50 วัน US พบถุงน้ำต่อกับท่อน้ำดีร่วม → choledochal cyst ไป definitive surgery ไม่ต้องทำ DISIDA"""])
save(Q, OUT)

# ---------- 65 ----------
mk(Q, 65, [27],
stem="""A 7-week-old boy has conjugated jaundice and acholic stools. Which test definitively confirms the most likely diagnosis?""",
opts=["Abdominal ultrasonography after fasting",
"Hepatobiliary scintigraphy with phenobarbital",
"Percutaneous liver biopsy",
"Intraoperative cholangiography",
"Magnetic resonance cholangiography"],
interp="""ทารก 7 สัปดาห์ conjugated jaundice + อุจจาระไม่มีสี → นึกถึง BA เป็นอันดับแรก → ถามการตรวจที่ยืนยันได้เด็ดขาด ต้องรู้ว่า gold standard คือการเห็นท่อน้ำดีโดยตรงด้วย IOC""",
why="""BA คือท่อน้ำดีนอกตับตันจากการอักเสบและพังผืด การยืนยันจึงต้อง<b>เห็นกายวิภาคท่อโดยตรง</b> = <b>intraoperative cholangiography (IOC)</b> ผ่าน laparoscopy หรือแผลเล็ก right subcostal: (1) ดู GB — <b>ฝ่อหรือมี white bile</b> ชวนนึกถึง BA (2) ฉีดสารทึบรังสีเข้า GB ดูว่า<b>ขึ้น hepatic duct</b> และ<b>ลง duodenum</b> ได้ไหม — ไม่ได้อย่างใดอย่างหนึ่ง = BA (3) ยืนยันแล้วทำ <b>Kasai + liver biopsy ต่อในการดมยาครั้งเดียว</b> · การตรวจอื่นเป็นเพียงคัดกรอง: US (triangular cord sens ~85%) · DISIDA ไวสูงแต่จำเพาะ ~70% · liver biopsy แม่นราว 90% · MRCP ในทารกมองท่อเล็กไม่ชัดจึง false positive สูง · ลายมือไฟล์ 78 หน้า 27 <b>"ถ้า gallbladder เป็น white bile → น่าจะ BA"</b> · สไลด์หน้า 27 ลายมือไฟล์ 79 <b>"* gold standard *"</b>""",
wrong={
"A":"""US หลังงดนมเป็นการตรวจแรกที่ต้องทำ ใช้หา triangular cord, ghost triad และ choledochal cyst แต่ผลลบไม่ตัด BA ผลบวกยังต้อง IOC · จะถูกถ้าทารก 5 สัปดาห์เหลือง conjugated คลำก้อนใต้ชายโครงขวา US เห็นถุงน้ำต่อกับท่อน้ำดีร่วม""",
"B":"""DISIDA หลัง phenobarbital ใช้ 'ตัด' BA เมื่อ isotope ถึงลำไส้ แต่ไม่ขับก็พบได้ใน hepatitis รุนแรง จึงยืนยันโรคไม่ได้ · ไม่มีสถานการณ์ใดที่ DISIDA ยืนยันโรคใน cholestatic infant ได้เด็ดขาด เพราะผลขับใช้ตัดโรค ส่วนผลไม่ขับไม่จำเพาะ""",
"C":"""Liver biopsy เห็น ductular proliferation, bile plug, portal fibrosis แม่นราว 90% แต่ไม่ได้เห็นท่อโดยตรง · จะถูกถ้าทารก 2 เดือนที่ DISIDA ขับถึงลำไส้แล้ว ยังเหลือง conjugated และนึกถึง neonatal giant cell hepatitis""",
"E":"""MRCP ในทารกมองไม่เห็นท่อเล็กปกติได้บ่อย ไวสูงแต่จำเพาะต่ำต่อ BA และต้องดมยา · เด่นเรื่องกายวิภาคท่อที่โป่ง · จะถูกถ้าเด็ก 4 ปีปวดท้อง เหลืองเป็นพัก ๆ US เห็นท่อน้ำดีร่วมโป่ง ต้องยืนยันชนิด Todani และ pancreaticobiliary maljunction"""},
trap="""เลือก US เพราะเป็นตรวจแรกและไม่รุกล้ำ หรือ liver biopsy เพราะแม่น 90% — 'ตรวจแรก' กับ 'ยืนยันเด็ดขาด' ต่างกัน · ยืนยัน = เห็นท่อตันจริงด้วย IOC ซึ่งต่อเป็น Kasai ได้ทันที""",
summary=[
"""<b>Gold standard วินิจฉัย BA = IOC</b> (laparotomy หรือ laparoscopy)""",
"""IOC: ดู GB (ฝ่อ/white bile) → ฉีด contrast ดู 'ขึ้น hepatic duct' + 'ลง duodenum' · ไม่ได้อย่างใดอย่างหนึ่ง = BA""",
"""ยืนยันแล้วทำ Kasai + liver biopsy ต่อในการดมยาครั้งเดียว""",
"""US = ตรวจแรก (triangular cord sens ~85%) · DISIDA = ตัด BA · Liver Bx ~90% · MRCP จำเพาะต่ำในทารก""",
"""ลายมือไฟล์ 79 หน้า 27: '* gold standard *' · '+ ทำ Dx ไปด้วยเลย'"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตัวพิมพ์สไลด์หน้า 27 'Diagnosis by Intraoperative cholangiography' และลายมือไฟล์ 79 '* gold standard *' ตรงกับ Holcomb and Ashcraft 7e (2020) · NASPGHAN/ESPGHAN 2017 เน้น liver biopsy ก่อน แต่ยังยืนยันด้วย IOC""",
mnemonic="""<b>'ยืนยัน BA ต้องเห็นท่อ = IOC'</b>""",
guide=G_BA+"""; """+G_NASP,
variants=[
"""ทารก 8 สัปดาห์ laparoscopy เห็น GB ฝ่อจนใส่สายฉีดไม่ได้ → ถือเป็น BA เลาะดู porta hepatis และทำ Kasai ต่อ""",
"""ทารก 6 สัปดาห์ IOC เห็น contrast เต็มท่อในตับและลงลำไส้ → ไม่ใช่ BA ทำ liver biopsy หาสาเหตุ""",
"""ทารก 7 สัปดาห์ US พบ triangular cord ชัด → ยังต้องยืนยันด้วย IOC ก่อน Kasai""",
"""ทารก 9 สัปดาห์ MRCP ไม่เห็น CBD → ยังไม่สรุป BA ต้อง IOC เพราะท่อปกติในทารกก็อาจมองไม่เห็น"""])

# ---------- 66 ----------
mk(Q, 66, [27],
stem="""A 52-day-old boy with persistent conjugated jaundice and pale stools undergoes laparoscopy. The gallbladder is small and contains clear, colorless fluid. Contrast injected into the gallbladder outlines a thin common bile duct and flows freely into the duodenum, but no hepatic or intrahepatic ducts opacify despite gentle occlusion of the distal duct. What is the most appropriate interpretation?""",
opts=["The biliary tree is patent, excluding biliary atresia",
"The findings confirm biliary atresia",
"The findings indicate a choledochal cyst",
"The study is nondiagnostic and must be repeated",
"Neonatal hepatitis with patent ducts is confirmed"],
interp="""ทารก 52 วัน cholestasis ทำ IOC: GB เล็กมีน้ำใสไม่มีสี contrast ลง duodenum ได้แต่ไม่ขึ้น hepatic duct แม้กดท่อปลาย → ถามการแปลผล ต้องรู้ว่าไม่ขึ้นท่อส่วนต้น = BA แม้ส่วนปลายเปิด""",
why="""การแปลผล IOC ต้องผ่าน<b>สองด่าน: contrast ต้อง 'ขึ้น' เต็ม hepatic duct และท่อในตับ และ 'ลง' duodenum</b> — ขาดอย่างใดอย่างหนึ่ง = BA · ใน BA ส่วนใหญ่ (type III ตาม Japanese classification &gt;90%) ตันถึงระดับ <b>porta hepatis</b> แต่บางรายยังมี <b>GB, cystic duct และ CBD ส่วนปลายเปิด</b> contrast จึงไหลลงลำไส้ได้ ทำให้คนหลงคิดว่าท่อเปิด · ต้อง<b>กดหรือหนีบท่อส่วนปลายเบา ๆ</b> เพื่อบังคับให้ contrast ย้อนขึ้น ถ้ายังไม่เห็นท่อส่วนต้น = ยืนยัน BA · <b>white bile</b> (น้ำใสไม่มีสี) ใน GB บอกว่าน้ำดีจากตับไม่เคยไหลลงมา · ขั้นต่อไปคือ Kasai ในการดมยาครั้งเดียว · ลายมือไฟล์ 79 หน้า 27 <b>"ถ้า ทำไม่ได้ อย่างใดอย่างหนึ่ง = BA//"</b> · สไลด์หน้า 27 ลายมือไฟล์ 79 บนภาพ X-ray <b>"ฉีดแต่ขึ้นไม่ได้"</b> <b>"↳ ลงได้"</b> <b>"Dx. biliary atresia"</b>""",
wrong={
"A":"""ท่อปกติต้องเห็น contrast ทั้งขึ้นท่อในตับและลงลำไส้ · โจทย์ลงได้อย่างเดียว ส่วนต้นไม่ติดสีแม้กดท่อปลาย จึงไม่ใช่ท่อเปิด · จะถูกถ้าทารก 50 วัน IOC เห็น contrast เต็ม hepatic duct ซ้ายขวาและท่อในตับ แล้วไหลลง duodenum""",
"C":"""Choledochal cyst เห็น contrast เติมท่อร่วมที่โป่งเป็นถุงหรือรูปกระสวย ไม่ใช่ CBD เล็กบาง และ GB มักมีน้ำดีสีเขียว · จะถูกถ้าทารก 6 สัปดาห์ IOC เห็น CBD โป่งรูปกระสวยกว้าง 2 cm ต่อกับท่อในตับที่ติดสีดี""",
"D":"""การตรวจนี้แปลผลได้ เพราะใส่สายใน GB สำเร็จ contrast ไหลลงลำไส้ และกดท่อปลายแล้ว ส่วนต้นก็ยังไม่ขึ้น · จะถูกถ้าทารก 7 สัปดาห์ IOC สายหลุดจาก GB contrast รั่วเข้าช่องท้องจนไม่เห็นท่อใดเลย""",
"E":"""ท่อเปิดเห็นได้เมื่อ contrast ขึ้นและลงครบ และ neonatal hepatitis ยืนยันด้วย liver biopsy ไม่ใช่ IOC · จะถูกถ้าทารก 8 สัปดาห์ IOC เห็นท่อเปิดครบ และ wedge biopsy พบ giant cell transformation ไม่มี ductular proliferation"""},
trap="""เห็น contrast 'ลงลำไส้ได้' แล้วสรุปว่าท่อเปิด — BA ที่ส่วนปลายเปิดมีจริง จุดตัดสินคือท่อส่วนต้นต้องติดสี · ต้องกดท่อปลายก่อนสรุป และ white bile ช่วยยืนยัน""",
summary=[
"""<b>IOC: ต้องขึ้น hepatic duct + ลง duodenum · ไม่ได้อย่างใดอย่างหนึ่ง = BA</b>""",
"""BA บางรายมี GB, cystic duct, CBD ส่วนปลายเปิด → contrast ลงลำไส้ได้แต่ไม่ขึ้น""",
"""กดหรือหนีบท่อส่วนปลายเบา ๆ เพื่อบังคับ contrast ขึ้นก่อนสรุป""",
"""White bile ใน GB = ไม่มีน้ำดีจากตับไหลลง → น่าจะ BA (ลายมือไฟล์ 78)""",
"""ยืนยัน BA → Kasai ในการดมยาครั้งเดียว · ไม่ใช่ BA → liver biopsy""",
"""Japanese classification: type I (ตันที่ CBD) · II (ที่ CHD) · III (ที่ porta hepatis &gt;90%)"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลายมือไฟล์ 79 หน้า 27 เขียนเคสนี้ตรงตัว ('ฉีดแต่ขึ้นไม่ได้' · '↳ ลงได้' · 'Dx. biliary atresia') และลายมือไฟล์ 78 ยืนยันเรื่อง white bile · ตรงกับ Holcomb and Ashcraft 7e (2020) ที่ให้ non-filling ของท่อส่วนต้นเป็นเกณฑ์ BA""",
mnemonic="""<b>'ขึ้นไม่ได้ ลงได้ ก็ยัง BA'</b> · ต้องผ่านทั้งขึ้นและลง""",
guide=G_BA,
variants=[
"""ทารก 7 สัปดาห์ IOC เห็น contrast ขึ้นท่อในตับครบแต่ไม่ลง duodenum แม้ฉีดซ้ำ → BA ชนิดตันส่วนปลาย (type I) วางแผนผ่าตัดตามกายวิภาค""",
"""ทารก 6 สัปดาห์เปิดดู GB พบน้ำดีสีเขียวเข้ม → BA ไม่น่าใช่ ยังต้องฉีด contrast ให้ครบสองด่าน""",
"""ทารก 9 สัปดาห์ GB ฝ่อเป็นแถบพังผืดไม่มีโพรง ใส่สายไม่ได้ → ถือเป็น BA เลาะ porta hepatis ทำ Kasai""",
"""ทารก 8 สัปดาห์ IOC ไม่ขึ้นส่วนต้น ตับแข็งเป็นตุ่มชัดเจน มี ascites → พิจารณาปลูกถ่ายตับแทน Kasai"""])

# ---------- 67 ----------
mk(Q, 67, [27, 28],
stem="""A 48-day-old girl with conjugated jaundice and acholic stools since early infancy undergoes intraoperative cholangiography, which shows no opacification of the proximal hepatic ducts. The liver is firm but not cirrhotic, and a fibrous cord replaces the common hepatic duct at the hilum. The surgeon proceeds with the standard corrective operation under the same anesthesia. Which description best fits this operation?""",
opts=["Hilar remnant excision with Roux-en-Y jejunum sewn to the porta",
"Temporary cholecystostomy tube drainage of the gallbladder",
"Balloon dilation and stenting of the narrowed hepatic ducts",
"Common bile duct exploration with stone clearance and T-tube drainage",
"Living-donor liver transplantation as the initial operation"],
interp="""ทารก 48 วัน IOC ไม่ขึ้นท่อส่วนต้น ท่อ CHD เป็นแท่งพังผืด ตับยังไม่แข็ง → BA ที่ต้องผ่าตัดแก้ทันที → ถามว่าผ่าตัดมาตรฐานทำอะไร ต้องรู้ขั้นตอน Kasai portoenterostomy""",
why="""<b>Kasai portoenterostomy (KPE)</b> ทำเมื่อยืนยัน BA และตับยังไม่แข็ง: (1) เลาะ GB และท่อนอกตับที่เป็นพังผืดขึ้นไปถึง <b>porta hepatis</b> (2) <b>ตัด fibrous cone ให้เสมอระดับ portal plate</b> ระหว่างแขนงซ้ายขวาของ portal vein — ในพังผืดนี้ยังมี<b>ท่อน้ำดีขนาดเล็กระดับจุลทรรศน์</b>ที่ต่อกับท่อในตับ หลีกเลี่ยงจี้ไฟที่ plate (3) ทำ <b>Roux-en-Y jejunal limb</b> ยาวราว 40 cm ยกขึ้นเย็บรอบขอบ portal plate ที่ตัด ให้น้ำดีซึมเข้าลำไส้ + jejunojejunostomy (4) ส่ง <b>liver biopsy</b> ประเมิน fibrosis · หลังผ่าตัดเฝ้าระวัง <b>cholangitis</b> ซึ่งเป็นภาวะแทรกซ้อนที่พบบ่อยที่สุด · ตัวพิมพ์สไลด์หน้า 27 <b>"Sectioned the obliterated bile duct remnant in the porta hepatis"</b> · สไลด์หน้า 28 ลายมือไฟล์ 79 <b>"ทำ @ porta hepatis"</b> <b>"เอา jejunal loop ไปรับ bile"</b>""",
wrong={
"B":"""Cholecystostomy ระบาย GB ชั่วคราว ไม่แก้การตันที่ porta hepatis และ GB ใน BA ไม่มีน้ำดีให้ระบาย · จะถูกถ้าผู้ป่วย 85 ปีใน ICU มี acute acalculous cholecystitis ป่วยหนักเกินกว่าจะผ่าตัด cholecystectomy""",
"C":"""Balloon dilation ใช้กับท่อที่มีโพรงแต่ตีบ ส่วน BA ท่อเป็นแท่งพังผืดไม่มีโพรงให้ใส่สาย · จะถูกถ้าเด็ก 6 ปีหลังตัด choledochal cyst + Roux-en-Y HJ เกิดรอยต่อตีบ ท่อในตับขยาย มี cholangitis ซ้ำ""",
"D":"""CBD exploration + T-tube ใช้เอานิ่วออกจากท่อร่วมที่มีโพรง ไม่ช่วยท่อที่ตันเป็นพังผืดถึง porta hepatis · จะถูกถ้าผู้ป่วย 60 ปีมีนิ่วใน CBD ขนาด 15 mm ที่ ERCP เอาออกไม่ได้ ระหว่างทำ cholecystectomy""",
"E":"""ปลูกถ่ายตับเป็นการผ่าตัดแรกใช้เมื่อ BA มาช้าจนตับแข็ง มี ascites หรือ portal hypertension แล้ว — ในโจทย์ตับยังไม่แข็งและอายุ &lt;60 วันจึงทำ Kasai ก่อน · จะถูกถ้าทารก 5 เดือนเพิ่งวินิจฉัย BA ตับแข็งเป็นตุ่ม มี ascites และ INR สูง"""},
trap="""นึกว่าแก้ BA ด้วยการ 'ขยายท่อ' หรือ 'ระบายน้ำดี' แบบท่อที่ตีบหรือมีนิ่ว — BA ไม่มีโพรงให้ขยายหรือระบาย ต้องตัดพังผืดถึง porta hepatis แล้วเอาลำไส้ไปรับน้ำดีที่ซึมออกจากผิวตัด""",
summary=[
"""<b>Kasai = ตัด fibrous remnant ถึง portal plate + Roux-en-Y jejunal limb เย็บที่ porta hepatis</b>""",
"""น้ำดีออกจากท่อขนาดจุลทรรศน์ใน fibrous cone — ห้ามจี้ไฟที่ plate""",
"""Roux limb ~40 cm + jejunojejunostomy · ส่ง liver biopsy ระหว่างผ่าตัด""",
"""ทำเมื่อยืนยัน BA และตับยังไม่แข็ง · ตับแข็งชัดเจน → พิจารณาปลูกถ่ายตับ""",
"""ภาวะแทรกซ้อนพบบ่อยสุดหลัง Kasai = cholangitis""",
"""ลายมือไฟล์ 79 หน้า 28: 'เอาไส้ไปรับน้ำดีจาก porta hepatis (bypass hepatic ducts)'"""],
opinion="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 27 'Sectioned the obliterated bile duct remnant in the porta hepatis' + 'Jejunal Roux loop' และแผนภาพสไลด์หน้า 28 · ตรงกับ Holcomb and Ashcraft 7e (2020) และ Nat Rev Dis Primers 2024""",
mnemonic="""<b>'ตัดตอ-ต่อไส้-ที่ porta'</b> = Kasai""",
guide=G_BA,
variants=[
"""ทารกหลัง Kasai 2 เดือน ไข้ อุจจาระกลับซีด bilirubin สูงขึ้น → ascending cholangitis ให้ IV antibiotics ทันที""",
"""ทารกหลัง Kasai กลับบ้าน → ให้ prophylactic antibiotic ลด cholangitis และติดตามสีอุจจาระ""",
"""ทารกหลัง Kasai อุจจาระมีสีและ bilirubin ลดเป็นปกติใน 3 เดือน → พยากรณ์รอดด้วยตับตัวเองดี""",
"""เด็ก 3 ปี choledochal cyst type I → ตัด cyst + Roux-en-Y hepaticojejunostomy ซึ่งต่อกับท่อที่มีโพรง ไม่ใช่ portoenterostomy"""])
# ---------- 68 ----------
mk(Q, 68, [28],
stem="""A 6-week-old boy with conjugated jaundice and acholic stools undergoes intraoperative cholangiography, which shows no filling of the hepatic ducts. A small gallbladder is present, but the common hepatic duct is a solid fibrous cord without a lumen. The surgeon plans biliary drainage using a Roux-en-Y jejunal limb. Which anastomosis is most appropriate?""",
opts=["Roux-en-Y hepaticojejunostomy to the common hepatic duct",
"Roux-en-Y cholecystojejunostomy to the gallbladder",
"Portoenterostomy to the transected portal plate",
"Choledochoduodenostomy to the distal common bile duct",
"Hepaticoduodenostomy to the hepatic duct confluence"],
interp="""ทารก 6 สัปดาห์ IOC ไม่ขึ้น hepatic duct · CHD เป็นแท่งพังผืดไม่มีโพรง มี GB เล็ก · จะใช้ Roux-en-Y jejunal limb → ถามว่าต่อลำไส้กับอะไร ต้องรู้ว่า BA ไม่มีท่อให้เย็บ ต้องต่อที่ portal plate""",
why="""ชื่อการผ่าตัดบอก<b>ตำแหน่งที่ลำไส้ไปต่อ</b>: <b>hepatico</b>jejunostomy = เย็บ mucosa ลำไส้กับ<b>ท่อ hepatic duct ที่มีโพรง</b> · <b>cholecysto</b>jejunostomy = ต่อกับ GB · <b>porto</b>enterostomy = ต่อกับ<b>ผิวตัดที่ porta hepatis</b> ซึ่งไม่มีท่อ — ใน BA ท่อนอกตับเป็นแท่งพังผืด<b>ไม่มีโพรงให้เย็บ</b> น้ำดีออกได้ทางท่อขนาดจุลทรรศน์ใน fibrous cone เท่านั้น จึงต้องตัด cone ให้เสมอ <b>portal plate</b> แล้วเย็บ Roux limb รอบผิวตัด = <b>Kasai portoenterostomy</b> · Roux-en-Y ใช้ทั้ง HJ และ Kasai จึงไม่ใช่ตัวตัดสิน — ตัวตัดสินคือมีโพรงท่อหรือไม่ · GB ที่ไม่ได้รับน้ำดีจากตับ ต่อไปก็ไม่ระบาย · HJ ใช้หลังตัด choledochal cyst หรือ bile duct injury · สไลด์หน้า 28 แผนภาพ <b>Portoenterostomy · Portal plate · Jejunum Roux loop</b> · ลายมือไฟล์ 79 <b>"↱ เอาไส้ไปรับน้ำดีจาก porta hepatis (bypass hepatic ducts)"</b>""",
wrong={
"A":"""HJ เย็บลำไส้กับท่อ hepatic duct ที่มีโพรง — ใน BA ท่อเป็นพังผืดไม่มีโพรงจึงเย็บไม่ได้ · จะถูกถ้าเด็ก 3 ปี choledochal cyst type I หลังตัด cyst และ GB แล้ว common hepatic duct มีโพรงปกติ ต้องต่อด้วย Roux-en-Y jejunal limb""",
"B":"""Cholecystojejunostomy ใช้ได้เมื่อน้ำดีจากตับไหลลง GB ผ่าน cystic duct — โจทย์ท่อต้นเป็นพังผืด GB จึงไม่ได้รับน้ำดี · จะถูกถ้าผู้ใหญ่มะเร็งหัวตับอ่อนผ่าตัดไม่ได้ ท่อร่วมส่วนปลายอุด GB โป่ง cystic duct เปิดดี ต้อง bypass""",
"D":"""Choledochoduodenostomy ต่อ CBD ที่ขยายกับ duodenum แก้การอุดส่วนปลาย ต้องมีท่อโป่งมีโพรง · ใน BA ส่วนต้นตันจึงไม่ช่วย · จะถูกถ้าผู้ป่วย 80 ปี CBD ขยาย 20 mm มีนิ่วหลายก้อนที่ ERCP เอาออกไม่ได้ ระหว่างผ่าตัดเปิดท่อเอานิ่ว""",
"E":"""Hepaticoduodenostomy เป็นทางเลือกแทน HJ หลังตัด choledochal cyst ต้องมีโพรงท่อเช่นกัน · จะถูกถ้าเด็ก 5 ปี choledochal cyst type I หลังตัด cyst แล้ว hepatic duct confluence มีโพรงปกติ ศัลยแพทย์เลือกต่อกับ duodenum แทน Roux limb"""},
trap="""เห็นคำว่า 'Roux-en-Y jejunal limb' แล้วเลือก hepaticojejunostomy ซึ่งคุ้นจาก choledochal cyst หรือเห็น 'มี GB' แล้วต่อกับ GB · ถามตัวเองว่าเย็บกับอะไรที่มีโพรง — BA ไม่มี จึงต้องเป็น portoenterostomy""",
summary=[
"""<b>BA: ท่อไม่มีโพรง → portoenterostomy ที่ portal plate</b> ไม่ใช่ HJ""",
"""ชื่อบอกตำแหน่งต่อ: hepatico- = hepatic duct · cholecysto- = GB · porto- = porta hepatis""",
"""Roux-en-Y ใช้ทั้ง Kasai และ HJ — ตัวแยกคือมีโพรงท่อหรือไม่""",
"""Choledochal cyst → cyst excision + cholecystectomy + Roux-en-Y HJ""",
"""Kasai: ตัด fibrous cone เสมอ portal plate · น้ำดีซึมจากท่อขนาดจุลทรรศน์""",
"""แผนภาพสไลด์หน้า 28: Portoenterostomy · Portal plate · Jejunum Roux loop · Jejunojejunostomy"""],
opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — แผนภาพสไลด์หน้า 28 (Nat Rev Dis Primers 2024) ระบุ Portoenterostomy ที่ Portal plate และลายมือไฟล์ 79 'bypass hepatic ducts' ตรงกับ Holcomb and Ashcraft 7e (2020) · ระวังสลับกับ choledochal cyst ซึ่งมีท่อให้เย็บจึงใช้ HJ""",
mnemonic="""<b>'มีท่อ = hepatico · ไม่มีท่อ = porto'</b>""",
guide=G_BA,
variants=[
"""ทารก BA ที่ GB, cystic duct และ CBD ยังเปิดแต่ท่อต้นตัน → บางศูนย์ทำ portocholecystostomy เย็บ GB เข้ากับ portal plate""",
"""ผู้ใหญ่ bile duct injury ระดับ hepatic duct confluence หลัง cholecystectomy → Roux-en-Y hepaticojejunostomy""",
"""ทารกหลัง Kasai อุจจาระมีสีแล้วกลับซีดพร้อมไข้ → cholangitis จาก Roux limb ให้ IV antibiotics""",
"""ทารกระหว่างผ่าตัดพบท่อตันเฉพาะ CBD ส่วนปลาย ท่อต้นโป่งมีโพรง (type I) → ต่อแบบ HJ ได้"""])

# ---------- 69 ----------
mk(Q, 69, [28, 41],
stem="""A 5-week-old girl has biliary atresia confirmed. Which modifiable factor most strongly improves native-liver survival after portoenterostomy?""",
opts=["Postoperative high-dose corticosteroids",
"Operation before 60 days of age",
"Laparoscopic rather than open approach",
"Prophylactic oral antibiotics",
"Ursodeoxycholic acid after surgery"],
interp="""ทารก 5 สัปดาห์ยืนยัน BA → ถามปัจจัยที่ 'ปรับได้' และมีผลมากที่สุดต่อการรอดด้วยตับตัวเองหลัง Kasai ต้องรู้ว่า time to KPE เป็นปัจจัยหลัก ยิ่งเร็วยิ่งดี โดยเฉพาะก่อน 60 วัน""",
why="""BA เป็นการอักเสบและพังผืดที่<b>ลุกลามต่อเนื่อง</b>: ท่อขนาดจุลทรรศน์ที่ porta hepatis ค่อย ๆ ฝ่อ และ fibrosis ในตับเพิ่มทุกสัปดาห์ → ยิ่งผ่าเร็ว ยิ่งมีท่อเหลือรับน้ำดี · ข้อมูลจากหลายประเทศตรงกันว่า<b>ผ่า &lt;60 วันได้ผลหายเหลืองและ native-liver survival ดีที่สุด</b> และลดลงชัดหลัง 90 วัน · ไต้หวันใช้ <b>stool color card</b> คัดกรอง ทำให้ผ่าเร็วขึ้นและผลดีขึ้น · ปัจจัยอื่นในสไลด์: biomarker ตอนผ่า (APRi, GGT, MMP-7), fibrosis และ<b>ความชำนาญของทีม</b> (หลายประเทศรวมศูนย์) · ตัวทำนายหลังผ่าที่ดีคือ <b>TB &lt;2 mg/dL ภายใน 3 เดือน</b> · steroid ขนาดสูงไม่เพิ่มผล (START trial, JAMA 2014) · สไลด์หน้า 28 <b>"Time to KPE"</b> <b>"As early as possible, &lt;60 days"</b>""",
wrong={
"A":"""Steroid ขนาดสูงหลัง Kasai หวังลดการอักเสบ แต่ START trial (JAMA 2014) ไม่เพิ่มการระบายน้ำดีที่ 6 เดือนหรือ native-liver survival ที่ 24 เดือน · ไม่มีสถานการณ์ใดที่ steroid เป็นปัจจัยหลักเพิ่มการรอด เพราะไม่มีหลักฐาน""",
"C":"""Laparoscopic Kasai ทำได้ในบางศูนย์ แต่ผลรอดด้วยตับตัวเองเท่ากันหรือแย่กว่า open จึงไม่ได้แนะนำเป็นมาตรฐาน · ไม่มีสถานการณ์ใดที่การเลือก laparoscopy เป็นปัจจัยหลักเพิ่ม native-liver survival เพราะไม่มีข้อมูลว่าดีกว่า open""",
"D":"""ยาปฏิชีวนะป้องกันลด cholangitis ซึ่งทำให้ตับเสื่อมเร็ว แต่ผลต่อการรอดน้อยกว่าเวลาผ่าตัด · จะถูกถ้าเด็ก 8 เดือนหลัง Kasai ที่อุจจาระมีสีและ bilirubin ปกติแล้ว แต่เป็น cholangitis ซ้ำ 3 ครั้งใน 4 เดือน""",
"E":"""UDCA ใช้กันแพร่หลายหลัง Kasai เพื่อกระตุ้นการไหลของน้ำดี แต่ไม่มี RCT ยืนยันว่าเพิ่ม native-liver survival · ไม่มีสถานการณ์ใดที่ UDCA เป็นปัจจัยหลักเพิ่มการรอดด้วยตับตัวเอง เพราะผลยังไม่มีหลักฐานชัด"""},
trap="""เลือกยาเสริมหลังผ่าเพราะดูเป็น 'การรักษา' ที่ปรับได้ — ยาเหล่านี้ไม่มีหลักฐานเพิ่มการรอด · สิ่งที่ปรับได้และมีผลมากที่สุดคือ 'ผ่าให้เร็ว' ซึ่งขึ้นกับการจับอุจจาระซีดและส่งต่อเร็ว""",
summary=[
"""<b>ปัจจัยปรับได้สำคัญสุด = ผ่า Kasai เร็ว &lt;60 วัน</b> (as early as possible)""",
"""ปัจจัยอื่น: biomarker (APRi, GGT, MMP-7) · fibrosis · ความชำนาญทีม""",
"""หลังผ่า: TB &lt;2 mg/dL ภายใน 3 เดือน = พยากรณ์ดี""",
"""Steroid ไม่เพิ่มผล (START trial 2014) · UDCA/antibiotic เป็นการดูแลเสริม""",
"""คัดกรองด้วย stool color card ทำให้ผ่าเร็วขึ้น (ไต้หวัน)""",
"""ลายมือไฟล์ 79 หน้า 28: 'รอดด้วยตับตัวเอง 50%' · 'ต้องทำ liver transplant 50%'"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 28 และ Nat Rev Dis Primers 2024 · ข้อสังเกต: ลายมือไฟล์ 78 สไลด์หน้า 41 'ผ่าใน 60-90 day' ขัดกับสไลด์หน้า 28 '&lt;60 days' ให้ยึด &lt;60 วัน ส่วนไฟล์ 79 หน้าเดียวกัน '(first 60 d ต้อง Dx.)' สอดคล้อง""",
mnemonic="""<b>'Kasai ก่อน 60 — ช้าวันไหนท่อฝ่อวันนั้น'</b>""",
guide=G_BA+"""; Bezerra JA et al. Use of corticosteroids after hepatoportoenterostomy for bile drainage in infants with biliary atresia: the START randomized clinical trial (JAMA 2014;311:1750–1759)""",
variants=[
"""ทารก 4 สัปดาห์อุจจาระสีซีดตรงช่องสีจางของ stool color card → ส่งตรวจ DB และส่งต่อศัลยแพทย์เด็กทันที""",
"""ทารกหลัง Kasai 3 เดือน TB ยัง 7 mg/dL อุจจาระซีด → พยากรณ์ไม่ดี เริ่มประเมินปลูกถ่ายตับ""",
"""ทารก 100 วันเพิ่งวินิจฉัย BA ตับยังไม่แข็ง → ยังทำ Kasai ได้ แม้โอกาสสำเร็จลดลง""",
"""ทารก BA ในจังหวัดห่างไกล → ส่งต่อศูนย์ที่ทำ Kasai บ่อย เพราะความชำนาญทีมมีผลต่อผลลัพธ์"""])

# ---------- 70 ----------
mk(Q, 70, [28],
stem="""A 9-month-old boy underwent portoenterostomy at 75 days of age. His stools never regained color, and total bilirubin remains 11 mg/dL. He now has ascites, splenomegaly, poor weight gain, and an INR of 1.9 despite parenteral vitamin K. Ultrasonography shows a coarse, nodular liver without dilated ducts or fluid collections. What is the most appropriate management?""",
opts=["Revision of the portoenterostomy",
"Intravenous methylprednisolone pulse therapy",
"Percutaneous transhepatic biliary drainage",
"Transjugular intrahepatic portosystemic shunt",
"Referral for liver transplantation"],
interp="""เด็ก 9 เดือนหลัง Kasai ที่อายุ 75 วัน อุจจาระไม่เคยมีสี TB 11 mg/dL มี ascites ม้ามโต โตช้า INR สูงแม้ให้ vitamin K ตับเป็นตุ่ม → failed Kasai + ตับแข็ง → ถามการรักษา ต้องรู้ว่าทางเดียวคือปลูกถ่ายตับ""",
why="""<b>Failed Kasai</b> = น้ำดีไม่ระบาย (อุจจาระไม่มีสี, TB ไม่ลดต่ำกว่า 2 mg/dL ใน 3 เดือน) → ตับแข็งต่อเนื่อง · ข้อบ่งชี้<b>ปลูกถ่ายตับ</b>: เหลืองไม่หาย, <b>portal hypertension</b> (ascites, ม้ามโต, varices), <b>synthetic failure</b> (INR สูงแม้ให้ vitamin K), <b>growth failure</b>, cholangitis ซ้ำ หรือ hepatopulmonary syndrome · BA เป็น<b>ข้อบ่งชี้ปลูกถ่ายตับที่พบบ่อยที่สุดในเด็ก</b> ส่วนใหญ่ใช้ <b>living donor left lateral segment</b> จากพ่อแม่ อัตรารอดหลังปลูกถ่าย 5 ปี &gt;90% · ไม่ควรรอจนทรุดหนัก เพราะภาวะทุพโภชนาการทำให้ผลแย่ลง · Redo Kasai ใช้เฉพาะรายที่เคยระบาย<b>ดีแล้วหยุดกะทันหันและตับยังไม่แข็ง</b> · สไลด์หน้า 28 ลายมือไฟล์ 79 <b>"รอดด้วยตับตัวเอง 50%"</b> <b>"ต้องทำ liver transplant 50%"</b>""",
wrong={
"A":"""Redo Kasai ใช้ในรายที่เคยระบายดีแล้วหยุดกะทันหันและตับยังไม่แข็ง — ผู้ป่วยในโจทย์ไม่เคยระบายและตับแข็งแล้ว การผ่าซ้ำทำให้ปลูกถ่ายยากขึ้น · จะถูกถ้าทารก 4 เดือนหลัง Kasai อุจจาระมีสี TB ลดเกือบปกติ แล้วซีดกลับทันที ตับยังไม่แข็ง""",
"B":"""Methylprednisolone pulse ไม่มีที่ใช้ในตับแข็งจาก failed Kasai และเพิ่มการติดเชื้อ · จะถูกถ้าเด็ก 1 ปีหลังปลูกถ่ายตับ 10 วัน AST/ALT และ bilirubin สูงขึ้น biopsy พบ acute cellular rejection""",
"C":"""PTBD ระบายท่อที่ขยายหรือถุงน้ำดี แต่โจทย์ไม่มีท่อขยายหรือ collection และไม่แก้ตับแข็ง · จะถูกถ้าเด็ก 2 ปีหลัง Kasai เป็น cholangitis ซ้ำ US พบถุงน้ำดีในตับ (bile lake) ขนาด 4 cm ไม่ตอบสนอง antibiotic""",
"D":"""TIPS ลดความดัน portal แต่ไม่แก้ cholestasis หรือ synthetic failure และทำยากในทารก · จะถูกถ้าผู้ใหญ่ 55 ปี alcoholic cirrhosis Child-Pugh B มี variceal bleeding ซ้ำแม้ได้ band ligation ร่วม non-selective β-blocker"""},
trap="""นึกว่าต้องแก้ที่ท่อ (redo Kasai, PTBD) หรือแก้ portal hypertension (TIPS) — ตับแข็งพร้อม synthetic failure และโตช้าคือ end-stage แล้ว แก้จุดเดียวไม่พอ ต้องเปลี่ยนตับ""",
summary=[
"""<b>Failed Kasai + ตับแข็ง/portal HT/synthetic failure/โตช้า → ปลูกถ่ายตับ</b>""",
"""Failed Kasai: อุจจาระไม่มีสี · TB ไม่ต่ำกว่า 2 mg/dL ใน 3 เดือน""",
"""BA = ข้อบ่งชี้ปลูกถ่ายตับที่พบบ่อยสุดในเด็ก · living donor left lateral segment · รอด 5 ปี &gt;90%""",
"""Redo Kasai เฉพาะเคยระบายดีแล้วหยุดกะทันหัน ตับยังไม่แข็ง""",
"""ลายมือไฟล์ 79 หน้า 28: 'รอดด้วยตับตัวเอง 50%' · 'ต้องทำ liver transplant 50%'""",
"""ลายมือไฟล์ 79 หน้า 28: 'มาทำ, liver แม่ (รพ.มี potential, มี donor, ผู้ดูแลดูแลได้ไหม)'"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 28 'Liver transplantation' และลายมือไฟล์ 79 'failed Kasai' + ลูกศรลงไปที่ปลูกถ่ายตับ · ตรงกับ Holcomb and Ashcraft 7e (2020) และ Nat Rev Dis Primers 2024 · ตัวเลข 50% ในลายมือเป็นภาพรวมโดยประมาณ""",
mnemonic="""<b>'Kasai ล้ม → เปลี่ยนตับ'</b> · ไม่รอจนทรุด""",
guide=G_BA+"""; AASLD/NASPGHAN Practice Guideline: Evaluation of the pediatric patient for liver transplantation (Hepatology 2014)""",
variants=[
"""เด็ก 1 ปีหลัง Kasai อุจจาระมีสี TB ปกติ แต่อาเจียนเป็นเลือดจาก varices → ส่องกล้อง band ligation ยังไม่ต้องปลูกถ่ายทันที""",
"""เด็ก 3 ปีหลัง Kasai เหนื่อยง่าย เขียวคล้ำ SpO2 ต่ำเมื่อยืน → hepatopulmonary syndrome เป็นข้อบ่งชี้ปลูกถ่ายตับ""",
"""ทารก 5 เดือนเพิ่งวินิจฉัย BA ตับแข็งชัด มี ascites → ปลูกถ่ายตับเป็นการผ่าตัดแรก""",
"""ทารกหลัง Kasai 3 เดือน TB 1.2 mg/dL อุจจาระสีเหลือง → ติดตามต่อด้วยตับตัวเอง"""])
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (รันซ้ำได้) =====
def _fx(Q, k, fld, old, new):
    q = Q[str(k)]
    def rep(s):
        if old in s: return s.replace(old, new)
        assert new in s, (k, fld, old[:40])
        return s
    if isinstance(q[fld], str): q[fld] = rep(q[fld])
    elif isinstance(q[fld], list): q[fld] = [rep(s) if (old in s or new in s) else s for s in q[fld]]; assert any(new in s for s in q[fld]), (k, fld)
    else: raise ValueError(fld)
_fx(Q, 64, 'opinion', "ลายมือไฟล์ 79 'DISIDA ไม่ควรทำถ้าอายุ &lt;60 วัน'", "ลายมือไฟล์ 79 ใต้ DISIDA 'ไม่ควรทำถ้าอายุ &lt;60 วัน'")
_fx(Q, 65, 'opinion', "'Diagnosis by Intraoperative cholangiography'", "'Diagnosis by' → 'Intraoperative cholangiography'")
_fx(Q, 70, 'why', "อัตรารอดหลังปลูกถ่าย 5 ปี &gt;90%", "อัตรารอดหลังปลูกถ่าย 5 ปีราว 90%")
_fx(Q, 70, 'summary', "รอด 5 ปี &gt;90%", "รอด 5 ปี ~90%")
save(Q, OUT)
