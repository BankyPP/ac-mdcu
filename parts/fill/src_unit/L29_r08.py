import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r08.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G_BA="""Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia; Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47"""
G_CC="""Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Choledochal cyst; Soares KC et al. Pediatric choledochal cysts: diagnosis and current management. Pediatr Surg Int 2017;33:637–650"""
ONLY=[int(x) for x in sys.argv[1:]]
def want(n): return not ONLY or n in ONLY

# ---------- 71 ----------
if want(71): mk(Q, 71, [28, 41],
stem="""A 75-day-old girl has had jaundice since 2 weeks of age with acholic stools. Intraoperative cholangiography confirms biliary atresia. The liver is firm but not nodular, the spleen is not palpable, and there is no ascites. Liver biopsy shows bridging fibrosis without cirrhosis. Her parents ask whether surgery is still worthwhile because she is older than 60 days. What is the most appropriate management?""",
opts=["Evaluation for primary liver transplantation",
"Ursodeoxycholic acid with bilirubin monitoring",
"High-dose corticosteroids as sole therapy",
"Kasai portoenterostomy without delay",
"Percutaneous transhepatic biliary drainage"],
interp="""ทารก 75 วัน BA ยืนยันด้วย IOC ตับยังไม่แข็ง ไม่มี ascites ไม่มีม้ามโต → ถามการรักษาเมื่ออายุเลย 60 วัน ต้องรู้ว่า 60 วันไม่ใช่เส้นห้ามทำ Kasai และ primary transplant ใช้เมื่อตับแข็งแล้ว""",
why="""อายุตอนทำ <b>Kasai portoenterostomy (KPE)</b> เป็นปัจจัยที่แก้ไขได้สำคัญสุด เพราะ BA เป็นการอักเสบและพังผืดที่<b>ลุกลามต่อเนื่อง</b> ยิ่งช้าท่อเล็กที่ porta hepatis ยิ่งฝ่อ · แต่ <b>&lt;60 วันคือเป้าที่ดีที่สุด ไม่ใช่เส้นตัด</b> — ผ่าหลัง 60 หรือ 90 วัน อัตราหายเหลืองและ native-liver survival ลดลงเป็นขั้น แต่ยังมีส่วนหนึ่งที่ระบายน้ำดีได้ และช่วยเลื่อนการปลูกถ่ายจนเด็กโตขึ้น · ข้อบ่งชี้ <b>primary liver transplantation</b> (ข้าม Kasai) คือมาช้าร่วมกับ <b>cirrhosis ชัด ascites portal hypertension หรือ synthetic failure</b> ซึ่งโจทย์ไม่มี · จึง<b>ทำ KPE ทันที</b> ไม่รอต่อ เพราะทุกสัปดาห์ fibrosis เพิ่ม · steroid และ UDCA เป็นยาเสริมหลังผ่า ไม่แทนการผ่า · สไลด์หน้า 28 <b>"Time to KPE"</b> <b>"As early as possible, &lt;60 days"</b>""",
wrong={
"A":"""Primary transplant ใช้เมื่อมาช้าและตับแข็งแล้ว — ราย&#8203;นี้ยังไม่มี cirrhosis หรือ portal hypertension การข้าม KPE เสียโอกาสรอดด้วยตับตัวเอง · จะถูกถ้าทารก BA อายุ 130 วัน ตับแข็งเป็นปุ่ม มี ascites ม้ามโต INR สูง""",
"B":"""UDCA ช่วยการไหลของน้ำดีเมื่อท่อเปิดอยู่ และใช้เสริมหลัง Kasai — ใน BA ท่อตันเป็นพังผืด ยาไม่ทำให้ท่อเปิด การรอดู bilirubin เสียเวลาทอง · จะถูกถ้าทารก 10 สัปดาห์ที่ IOC เห็นท่อน้ำดีเปิดตลอดสาย cholestasis จาก parenteral nutrition""",
"C":"""Steroid ขนาดสูงหลัง Kasai ไม่เพิ่มการหายเหลืองหรือ native-liver survival (START trial, JAMA 2014) และให้เดี่ยวไม่แก้ท่อที่ตัน · จะถูกถ้าเด็ก 8 ปีตับอักเสบ ANA และ ASMA บวก IgG สูง biopsy เป็น interface hepatitis""",
"E":"""PTBD ระบายท่อในตับที่ขยาย — ใน BA ท่อในตับไม่ขยาย เข็มเข้าไม่ได้ และไม่แก้ท่อนอกตับที่ตัน · จะถูกถ้าเด็ก 6 ปีหลังตัด choledochal cyst + Roux-en-Y HJ เกิดรอยต่อตีบ ท่อในตับขยาย มี cholangitis และส่องกล้องเข้า Roux loop ไม่ถึง"""},
trap="""เห็นอายุ 75 วันแล้วจำว่า 'เลย 60 วัน = ไป transplant' — 60 วันคือเป้าที่ดีที่สุด ไม่ใช่เส้นห้าม · ตัวแยกคือสภาพตับ: ยังไม่ cirrhosis ไม่มี portal hypertension → Kasai ทันที · ตับแข็ง มี ascites แล้ว → primary transplant""",
summary=[
"""<b>BA อายุเลย 60 วันแต่ตับยังไม่แข็ง → Kasai ทันที</b> ไม่ข้ามไป transplant""",
"""เป้า KPE <b>&lt;60 วัน</b> ผลดีที่สุด · ผลลดลงเป็นขั้นหลัง 60 และ 90 วัน แต่ยังได้ประโยชน์""",
"""Primary liver transplant: มาช้า + <b>cirrhosis · ascites · portal hypertension · synthetic failure</b>""",
"""ปัจจัยต่อผล KPE: อายุ · biomarker (APRi, GGT, MMP-7) · fibrosis · ความชำนาญทีม""",
"""หลัง KPE TB <b>&lt;2 mg/dL ภายใน 3 เดือน</b> = พยากรณ์ดี · ไม่หาย → ประเมิน transplant""",
"""ลายมือไฟล์ 78 สไลด์หน้า 41 "ผ่าใน 60-90 day" ขัดตัวพิมพ์สไลด์หน้า 28 — ยึดเร็วที่สุด &lt;60 วัน"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — Holcomb and Ashcraft 7e (2020) ไม่มีอายุตัดเด็ดขาด ใช้สภาพตับตัดสิน · ลายมือไฟล์ 78 สไลด์หน้า 41 'ผ่าใน 60-90 day' ขัดกับ '&lt;60 days' ของสไลด์หน้า 28 ให้ยึด &lt;60 วัน · ไฟล์ 79 หน้าเดียวกัน '(first 60 d ต้อง Dx.)' สอดคล้อง""",
mnemonic="""<b>'60 = เป้า ไม่ใช่กำแพง'</b> — ตับยังนุ่ม → Kasai · ตับแข็งมีน้ำในท้อง → Transplant""",
guide=G_BA+"""; Bezerra JA et al. (START trial) JAMA 2014;311:1750–1759""",
variants=[
"""ทารก BA อายุ 50 วัน ได้คิวผ่าตัดอีก 3 สัปดาห์ → เลื่อนให้ทำ KPE เร็วที่สุด เพราะทุกสัปดาห์ fibrosis เพิ่ม""",
"""ทารกหลัง KPE 2 สัปดาห์ มีไข้ อุจจาระกลับซีด TB สูงขึ้น → ascending cholangitis ให้ IV antibiotic ทันที""",
"""ทารก BA ร่วม polysplenia และ preduodenal portal vein (BASM) → ยังทำ KPE แต่ผลมักแย่กว่า ต้องวางแผนหลอดเลือดก่อนผ่า"""])

# ---------- 72 ----------
if want(72): mk(Q, 72, [29],
stem="""A 4-year-old girl has congenital dilatation of the common bile duct on ultrasonography. Which statement about this condition is correct?""",
opts=["It is an acquired lesion caused by gallstone obstruction",
"Its incidence is higher in Asian populations",
"It occurs predominantly in boys",
"It is confined to the intrahepatic ducts",
"It usually resolves spontaneously by school age"],
interp="""เด็กหญิง 4 ปี US พบท่อน้ำดีร่วมโป่งแต่กำเนิด = choledochal cyst → ถามข้อเท็จจริงพื้นฐานของโรค ต้องรู้นิยาม ระบาดวิทยา (เอเชียสูงกว่าตะวันตก หญิงมากกว่าชาย) และธรรมชาติของโรค""",
why="""Choledochal cyst คือ<b>การโป่งพองแต่กำเนิดของท่อน้ำดี (congenital dilatation of the biliary tree)</b> ได้ทั้งนอกและในตับ · ระบาดวิทยาเด่น: <b>พบในเอเชียสูงกว่าตะวันตกมาก</b> (เอเชีย ~1:13,000 ตะวันตก ~1:100,000–150,000 ญี่ปุ่นบางรายงานสูงถึง ~1:1,000) · <b>หญิง:ชาย ~3–4:1</b> · ส่วนใหญ่วินิจฉัยใน<b>วัยเด็ก</b> และพบจาก prenatal US มากขึ้น · ชนิดพบบ่อยสุดคือ <b>Todani I</b> (ท่อนอกตับโป่ง) ส่วน Caroli ที่โป่งเฉพาะในตับพบน้อยสุด · สาเหตุหลักคือ <b>APBDU</b> ไม่ใช่นิ่ว · โรค<b>ไม่ยุบเอง</b> และเสี่ยง<b>มะเร็งท่อน้ำดีและถุงน้ำดีที่เพิ่มตามอายุ</b> จึงต้องผ่าตัดเอาถุงออก ไม่ใช่เฝ้าดู · สไลด์หน้า 29 <b>"Asian - 1:13,000"</b> ลายมือไฟล์ 79 <b>"incidence สูงกว่ามาก"</b>""",
wrong={
"A":"""CBD ขยายจากนิ่วอุดปลายเป็นภาวะ<b>ทุติยภูมิ</b> ท่อขยายสม่ำเสมอเหนือจุดอุด ไม่ใช่ congenital cyst · จะถูกถ้าหญิง 55 ปีปวดท้องขวาบน เหลือง US พบนิ่วอุดปลาย CBD ท่อขยายทั้งสายเหนือนิ่ว ภาพเก่าเมื่อปีก่อนท่อขนาดปกติ""",
"C":"""ผิด — choledochal cyst พบใน<b>หญิงมากกว่าชาย ~3–4:1</b> · จะถูกถ้าทารกชาย 4 สัปดาห์อาเจียนพุ่งไม่มีน้ำดีหลังกินนม คลำได้ก้อนรูปมะกอกที่ลิ้นปี่ (hypertrophic pyloric stenosis ชาย:หญิง ~4:1)""",
"D":"""การโป่งเฉพาะในตับโดยท่อนอกตับปกติคือ Todani V (Caroli) ซึ่งพบน้อยที่สุด — โจทย์ระบุ CBD โป่ง และชนิดส่วนใหญ่เป็นท่อนอกตับ · จะถูกถ้าเด็ก 10 ปี cholangitis ซ้ำ MRCP พบถุงน้ำหลายถุงในตับต่อกับท่อน้ำดี CBD ขนาดปกติ""",
"E":"""Choledochal cyst ไม่ยุบเอง แทรกซ้อนเพิ่มตามเวลา (cholangitis, นิ่ว, มะเร็ง) จึงต้องผ่าตัด · จะถูกถ้าเด็ก 1 ปีมีก้อนนุ่มที่สะดือ ผิวหนังปกติคลุม ดันกลับได้ รู fascia ~1 cm (umbilical hernia ส่วนใหญ่ปิดเองภายใน 4–5 ปี)"""},
trap="""จำว่าโรคท่อน้ำดีพบในชาวตะวันตกหรือเพศชายมากกว่า หรือคิดว่าถุงน้ำในเด็กยุบเองได้ — choledochal cyst: เอเชีย &gt; ตะวันตก · หญิง &gt; ชาย · ไม่ยุบเอง ต้องตัดออกเพราะเสี่ยงมะเร็ง""",
summary=[
"""นิยาม: <b>congenital dilatation of the biliary tree</b> — นอกตับ ในตับ หรือทั้งคู่""",
"""<b>Asian ~1:13,000 &gt; Western ~1:100,000</b> · ญี่ปุ่นบางรายงาน ~1:1,000""",
"""<b>หญิง:ชาย ~3–4:1</b> · ส่วนใหญ่วินิจฉัยในวัยเด็ก · prenatal US พบมากขึ้น""",
"""สาเหตุหลัก <b>APBDU</b> — ลายมือไฟล์ 78 "ตรงที่ bile duct &amp; pancreatic duct มาเจอกัน\"""",
"""ชนิดพบบ่อยสุด Todani I · Caroli (V) พบน้อยสุด""",
"""ไม่ยุบเอง · เสี่ยง cholangiocarcinoma และ GB cancer เพิ่มตามอายุ → excision"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 29 (Asian 1:13,000 เทียบ Western 1:100,000) และลายมือไฟล์ 79 'incidence สูงกว่ามาก' · ตรงกับ Holcomb and Ashcraft 7e (2020) · ตัวเลขอุบัติการณ์ต่างกันตามรายงาน แต่ทิศทางเอเชียสูงกว่าตรงกันทุกแหล่ง""",
mnemonic="""<b>'Cyst ชอบ Asian Girl'</b> — เอเชีย · หญิง""",
guide=G_CC,
variants=[
"""หญิงตั้งครรภ์ 22 สัปดาห์ US เห็นถุงน้ำใต้ตับทารกแยกจาก GB → สงสัย choledochal cyst ตรวจ US ซ้ำหลังคลอด""",
"""เด็กหญิง 6 ปีปวดท้องเป็นพัก ๆ ไม่เหลือง US พบ CBD โป่งรูปกระสวย → ยังต้องผ่าตัด แม้ไม่เหลือง""",
"""ผู้ใหญ่ 45 ปีเคยทำ cystoduodenostomy ตอนเด็ก → เสี่ยง cholangiocarcinoma สูง ควรตัดถุงที่เหลือออก"""])

# ---------- 73 ----------
if want(73): mk(Q, 73, [29],
stem="""A 3-year-old girl has recurrent upper abdominal pain. MRCP shows fusiform dilatation of the common bile duct, and the common bile duct and pancreatic duct join outside the duodenal wall, forming a long common channel. Bile obtained at surgery has a markedly elevated amylase level. Which mechanism best explains this bile duct abnormality?""",
opts=["Intrauterine viral obliteration of the extrahepatic ducts",
"Reflux of pancreatic juice into the bile duct",
"Obstruction of the duct by an impacted gallstone",
"Immune-mediated fibrosing stricture of the bile ducts",
"Chronic liver fluke infestation of the bile ducts"],
interp="""เด็ก 3 ปี CBD โป่ง ท่อตับอ่อนกับท่อน้ำดีบรรจบนอกผนัง duodenum เป็น long common channel น้ำดีมี amylase สูง → ถามกลไกการเกิดถุง ต้องรู้ทฤษฎี APBDU ที่น้ำย่อยตับอ่อนไหลย้อน""",
why="""ปกติท่อน้ำดีกับท่อตับอ่อนบรรจบกัน<b>ในผนัง duodenum</b> ซึ่ง sphincter of Oddi คุมทั้งสองท่อ · ใน <b>APBDU</b> จุดบรรจบอยู่<b>นอกผนัง duodenum</b> เกิด<b>ทางร่วมยาว (long common channel)</b> ที่ sphincter คุมไม่ได้ และเพราะ<b>ความดันท่อตับอ่อนสูงกว่าท่อน้ำดี</b> น้ำย่อยตับอ่อนจึง<b>ไหลย้อนเข้าท่อน้ำดี</b> เอนไซม์ที่ถูกกระตุ้นทำลายผนังท่อ → อักเสบ ผนังอ่อน → โป่ง · หลักฐานคือ <b>amylase ในน้ำดีสูง</b> · พบ APBDU ในผู้ป่วย choledochal cyst ส่วนใหญ่ · reflux ยังทำให้เยื่อบุเกิด dysplasia → <b>มะเร็งท่อน้ำดีและถุงน้ำดี</b> และ protein plug ในทางร่วม → <b>pancreatitis</b> · ทฤษฎีอื่นในสไลด์ (ผนังท่ออ่อน ท่อส่วนปลายอุด sphincter ผิดปกติ) อธิบายรายที่ไม่มี APBDU · สไลด์หน้า 29 <b>"Anomalous pancreaticobiliary union (APBDU)"</b> ลายมือไฟล์ 78 <b>"ตรงที่ bile duct &amp; pancreatic duct มาเจอกัน"</b>""",
wrong={
"A":"""การอักเสบทำลายท่อนอกตับจนตันเป็นพังผืดคือกลไกที่เสนอใน BA — ท่อ<b>ตัน ไม่โป่ง</b> และไม่เกี่ยวกับรอยต่อท่อตับอ่อน · จะถูกถ้าทารก 6 สัปดาห์เหลือง อุจจาระซีด US เห็น triangular cord และ IOC ไม่เห็นท่อนอกตับ""",
"C":"""นิ่วอุดปลาย CBD ทำให้ท่อเหนือจุดอุดขยายแบบทุติยภูมิ รอยต่อท่อปกติ และน้ำดีไม่มี amylase สูง · จะถูกถ้าเด็ก 10 ปี hereditary spherocytosis เหลือง US พบนิ่วอุดปลาย CBD ท่อขยายเหนือนิ่ว รอยต่อปกติ""",
"D":"""Primary sclerosing cholangitis ทำให้ท่อตีบสลับขยายเป็นลูกปัด (beading) ไม่ใช่ถุงโป่งเดี่ยวกับ long common channel · จะถูกถ้าวัยรุ่น 15 ปีเป็น ulcerative colitis ALP สูง MRCP เห็นท่อในและนอกตับตีบสลับขยายเป็นลูกปัด""",
"E":"""Opisthorchis viverrini พบมากในอีสาน ทำให้ท่อในตับอักเสบเรื้อรัง ขยาย และเป็นปัจจัยเสี่ยงหลักของ cholangiocarcinoma ในไทย — พบในผู้ใหญ่ที่กินปลาดิบ · จะถูกถ้าชาย 50 ปีชาวอีสานกินก้อยปลาดิบประจำ อุจจาระพบไข่พยาธิ ท่อในตับขยายทั่วไป"""},
trap="""เห็น CBD โป่งแล้วคิดว่าต้องมีอะไรอุดปลายท่อ (นิ่ว) — ตัวชี้คือ long common channel + amylase ในน้ำดีสูง = น้ำย่อยตับอ่อนไหลย้อนกัดผนังท่อ · อุดจากนิ่ว → ท่อขยายทุติยภูมิ รอยต่อปกติ""",
summary=[
"""<b>APBDU</b> = ท่อน้ำดีกับท่อตับอ่อนบรรจบ<b>นอกผนัง duodenum</b> → long common channel พ้นการคุมของ sphincter of Oddi""",
"""ความดันท่อตับอ่อน &gt; ท่อน้ำดี → <b>pancreatic juice reflux</b> → ผนังท่ออักเสบ อ่อน โป่ง""",
"""หลักฐาน: <b>amylase ในน้ำดีสูง</b>""",
"""ผลตามมา: cholangitis · <b>pancreatitis</b> (protein plug) · dysplasia → <b>cholangiocarcinoma, GB cancer</b>""",
"""สาเหตุอื่นในสไลด์: weak bile duct wall · distal biliary obstruction · sphincter of Oddi dysfunction""",
"""ผ่าตัดต้องตัดถุงลงไปถึงรอยต่อ เพื่อแยกทางน้ำดีออกจากทางน้ำย่อยตับอ่อน"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 29 ให้ APBDU เป็นสาเหตุแรก ลายมือไฟล์ 78 และไฟล์ 79 'pancreatobiliary junction. abn.' ตรงกัน · Holcomb and Ashcraft 7e (2020) ถือ reflux เป็นกลไกหลักแต่ไม่อธิบายทุกราย สอดคล้องกับสไลด์ 'incompletely understood'""",
mnemonic="""<b>'Channel ยาว น้ำย่อยย้อน ท่อโป่ง'</b>""",
guide=G_CC,
variants=[
"""ผู้ใหญ่ 50 ปีมี APBDU แต่ท่อน้ำดีไม่โป่ง → เสี่ยงมะเร็งถุงน้ำดีสูง แนะนำ prophylactic cholecystectomy""",
"""เด็ก 5 ปี pancreatitis ซ้ำ MRCP พบ long common channel มี protein plug → APBDU เป็นสาเหตุ""",
"""ระหว่างตัดถุง ศัลยแพทย์เลาะส่วนปลายลงในเนื้อตับอ่อน → ตัดให้ชิดรอยต่อแต่ไม่ทำลาย pancreatic duct"""])

# ---------- 74 ----------
if want(74): mk(Q, 74, [30],
stem="""A 3-year-old girl has a choledochal cyst. Which Todani type is most likely?""",
opts=["Type II, a diverticulum of the duct",
"Type III, a choledochocele",
"Type IVa, intra- and extrahepatic cysts",
"Type V, Caroli disease",
"Type I, extrahepatic dilatation"],
interp="""เด็กหญิง 3 ปีเป็น choledochal cyst ไม่มีภาพบอกชนิด → ถามชนิดตาม Todani ที่น่าจะเป็นที่สุด ต้องรู้สัดส่วนแต่ละชนิด: type I ท่อนอกตับโป่งพบมากที่สุด รองลงมา IVa""",
why="""<b>Todani classification</b> แบ่งตามตำแหน่งและรูปร่างท่อที่โป่ง: <b>I</b> ท่อนอกตับโป่ง (Ia cystic · Ib focal · Ic fusiform) · <b>II</b> diverticulum ยื่นจาก CBD · <b>III</b> choledochocele โป่งที่ปลาย CBD ในผนัง duodenum · <b>IVa</b> โป่งทั้งในและนอกตับ · <b>IVb</b> หลายถุงนอกตับ · <b>V</b> Caroli เฉพาะในตับ · สัดส่วน: <b>type I พบมากที่สุด</b> (~50–90% ตามรายงาน มักอ้าง ~80%) · <b>IVa</b> อันดับสอง · II, III, V แต่ละชนิดเพียงไม่กี่เปอร์เซ็นต์ · ไม่มีข้อมูลภาพเพิ่ม → <b>น่าจะเป็น type I</b> · แยก type เพราะกำหนดการผ่าตัด: I และ IVa ตัดท่อนอกตับ + Roux-en-Y HJ · III มักทำ endoscopic sphincterotomy · V จำกัดกลีบ → hepatectomy ทั่วตับ → transplant · สไลด์หน้า 30 ลายมือไฟล์ 78 <b>"เจอบ่อยในเด็ก"</b> ลายมือไฟล์ 79 <b>"MIC"</b>""",
wrong={
"A":"""Type II เป็นถุงยื่นจากผนังด้านข้าง CBD มีคอเชื่อม ท่อหลักขนาดปกติ พบน้อยมาก · จะถูกถ้าเด็ก 8 ปีปวดท้องขวาบน MRCP พบถุงกลมยื่นจากด้านข้าง CBD มีคอเล็กเชื่อม CBD เหนือและใต้ถุงขนาดปกติ""",
"B":"""Choledochocele คือปลาย CBD โป่งอยู่ในผนัง duodenum พบน้อย มักมาในผู้ใหญ่ด้วย pancreatitis · จะถูกถ้าหญิง 30 ปี pancreatitis ซ้ำ ERCP เห็นถุงนูนเข้าใน lumen duodenum ที่ปลาย CBD ส่วนท่อเหนือขึ้นไปปกติ""",
"C":"""IVa มีถุงทั้งในและนอกตับ เป็นชนิดพบบ่อยอันดับสอง ไม่ใช่อันดับแรก · จะถูกถ้าเด็ก 5 ปี MRCP พบ CBD โป่งเป็นถุงร่วมกับท่อในตับโป่งเป็นถุงหลายตำแหน่ง ไม่ใช่แค่ขยายเป็นกรวยเหนือถุง""",
"D":"""Caroli คือการโป่งเป็นถุงของท่อ<b>ในตับเท่านั้น</b> พบน้อยที่สุด สัมพันธ์ ARPKD และ congenital hepatic fibrosis · จะถูกถ้าเด็ก 10 ปี cholangitis ซ้ำ MRCP เห็นถุงในตับหลายถุงมี central dot sign โดย CBD ขนาดปกติ"""},
trap="""จำว่า type IV 'มีทั้งในและนอกตับ' แล้วคิดว่าครอบคลุมจึงพบบ่อย หรือสับสนกับ Caroli — ภาพหลักของโรคคือ CBD โป่ง = type I · IVa อันดับสอง · II, III, V พบน้อย""",
summary=[
"""<b>Todani I (ท่อนอกตับโป่ง) พบบ่อยที่สุด</b> มักอ้าง ~80% · IVa อันดับสอง""",
"""Type I: Ia cystic · Ib focal · Ic fusiform""",
"""II diverticulum · III choledochocele ในผนัง duodenum · IVb หลายถุงนอกตับ""",
"""V Caroli: เฉพาะในตับ ไม่มี extrahepatic dilatation พบน้อยสุด""",
"""รักษาตาม type: I และ IVa → excision + Roux-en-Y HJ · III → endoscopic sphincterotomy · V → hepatectomy หรือ transplant""",
"""ลายมือไฟล์ 79 สไลด์หน้า 30 "Tx. ด้วย Kasai ASAP within 60 d" เป็นเรื่อง BA ไม่ใช่การรักษา choledochal cyst"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ลายมือสองไฟล์ตรงกัน (78 'เจอบ่อยในเด็ก' · 79 'MIC') และตรง Soares 2017 · ระวัง: ลายมือไฟล์ 79 หน้าเดียวกัน 'Tx. ด้วย Kasai ASAP within 60 d' จดผิดที่ เป็นการรักษา BA ส่วน choledochal cyst ใช้ cyst excision + Roux-en-Y HJ""",
mnemonic="""<b>'I = อันดับ 1 · V = ในตับล้วน หายากสุด'</b>""",
guide=G_CC+"""; Todani T et al. Congenital bile duct cysts: classification, operative procedures, and review of thirty-seven cases. Am J Surg 1977;134:263–269""",
variants=[
"""ทารก 3 เดือน prenatal US พบถุงใต้ตับ MRCP เป็น CBD โป่งทั้งสาย ท่อในตับปกติ → type Ia ผ่าตัดตัดถุงในขวบปีแรก""",
"""เด็ก 7 ปีหลังตัดถุง type IVa ยังมีถุงในตับเหลือ → ติดตามระยะยาว เสี่ยงนิ่วในตับ cholangitis และมะเร็ง""",
"""เด็ก 6 ปี MRCP เห็นถุงหลายถุงเรียงตามแนว CBD ท่อในตับปกติ → type IVb"""])

# ---------- 75 ----------
if want(75): mk(Q, 75, [30],
stem="""A 9-year-old boy has had three episodes of fever, right upper quadrant pain, and jaundice in 1 year. MRCP shows multiple saccular dilatations of the intrahepatic bile ducts communicating with the biliary tree. The common hepatic and common bile ducts are of normal caliber. Contrast-enhanced CT shows small enhancing dots within the dilated ducts. Which Todani type is this?""",
opts=["Type Ia", "Type III", "Type IVa", "Type V", "Type IVb"],
interp="""เด็ก 9 ปี cholangitis ซ้ำ MRCP มีถุงหลายถุงเฉพาะท่อในตับ ท่อนอกตับขนาดปกติ CT มีจุด enhance ในถุง → ถามชนิด Todani ต้องแยก V (ในตับล้วน) จาก IVa (ในและนอกตับ)""",
why="""ตัวตัดสินคือ<b>ท่อนอกตับขนาดปกติ</b> — ถุงอยู่<b>เฉพาะในตับ</b> = <b>Todani V (Caroli disease)</b> · ถ้า CBD โป่งร่วมด้วยจะเป็น IVa · Caroli คือการโป่งเป็นถุงแต่กำเนิดของท่อในตับขนาดใหญ่จาก ductal plate malformation สัมพันธ์กับ <b>ARPKD</b> · ถ้ามี <b>congenital hepatic fibrosis</b> ร่วม = <b>Caroli syndrome</b> → portal hypertension · <b>central dot sign</b> = กิ่ง portal vein อยู่กลางท่อที่โป่ง ยืนยันว่าเป็นท่อน้ำดี ไม่ใช่ซีสต์ตับธรรมดา · แทรกซ้อนจากน้ำดีค้าง: <b>cholangitis ซ้ำ นิ่วในตับ ฝีในตับ</b> และ cholangiocarcinoma · รักษาต่างจาก type I: <b>จำกัดกลีบเดียว → hepatectomy</b> · ทั่วตับหรือ Caroli syndrome → <b>liver transplant</b> เพราะไม่มีถุงนอกตับให้ตัดแล้วทำ HJ · สไลด์หน้า 30 <b>"Caroli disease - intrahepatic cystic dilatation without extrahepatic dilatation"</b>""",
wrong={
"A":"""Ia คือท่อนอกตับโป่งเป็นถุงทั้งสาย ท่อในตับปกติหรือขยายเล็กน้อยเหนือถุง — ตรงข้ามกับโจทย์ที่ท่อนอกตับปกติ · จะถูกถ้าเด็ก 3 ปี MRCP พบ CBD และ CHD โป่งเป็นถุงใหญ่ตลอดสาย ท่อในตับขนาดปกติ""",
"B":"""Choledochocele คือปลาย CBD โป่งในผนัง duodenum ท่อในตับปกติ · จะถูกถ้าชาย 40 ปีปวดท้องหลังอาหาร endoscopic US พบถุงผนังบางที่ปลาย CBD ยื่นเข้าใน lumen duodenum ท่อเหนือขึ้นไปปกติ""",
"C":"""IVa มีถุงทั้งในและนอกตับ — ภาพในตับคล้าย Caroli แต่ CBD ต้องโป่งด้วย ซึ่งโจทย์ระบุว่าปกติ · จะถูกถ้าเด็ก 6 ปี MRCP พบถุงหลายถุงในตับร่วมกับ CBD โป่งเป็นถุงขนาด 3 cm""",
"E":"""IVb คือถุงหลายถุงตามท่อนอกตับ ท่อในตับปกติ — ตรงข้ามกับโจทย์ · จะถูกถ้าเด็ก 7 ปี MRCP พบ CBD โป่งเป็นถุงหลายตำแหน่งต่อกันเป็นพวง ท่อในตับขนาดปกติ"""},
trap="""เห็นถุงหลายถุงในตับแล้วตอบ IVa เพราะจำว่า IV = multiple cysts — IVa ต้องมีท่อนอกตับโป่งด้วย · ในตับล้วน + CBD ปกติ = V (Caroli) · central dot sign ช่วยยืนยันว่าเป็นท่อ""",
summary=[
"""<b>ถุงเฉพาะท่อในตับ + ท่อนอกตับปกติ = Todani V (Caroli)</b>""",
"""IVa = ในตับ + นอกตับ · IVb = หลายถุงนอกตับ · I = นอกตับ""",
"""<b>Central dot sign</b> = กิ่ง portal vein กลางท่อที่โป่ง""",
"""สัมพันธ์ <b>ARPKD</b> · ร่วม congenital hepatic fibrosis = <b>Caroli syndrome</b> → portal hypertension""",
"""แทรกซ้อน: cholangitis ซ้ำ · นิ่วในตับ · ฝีในตับ · cholangiocarcinoma""",
"""รักษา: จำกัดกลีบ → <b>hepatectomy</b> · ทั่วตับ → <b>liver transplant</b>"""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงนิยามตัวพิมพ์สไลด์หน้า 30 ที่ไฟล์ 78 ไฮไลต์ไว้ และ Soares 2017 · ข้อสังเกต: ผู้เชี่ยวชาญบางส่วนแยก Caroli ออกจากกลุ่ม choledochal cyst เพราะกลไกเป็น ductal plate malformation และรักษาต่างกัน แต่ใน Todani ยังเป็น type V""",
mnemonic="""<b>'Caroli = Contained ในตับ'</b> · CBD ปกติ = V · CBD โป่ง = IVa""",
guide=G_CC+"""; Todani T et al. Am J Surg 1977;134:263–269""",
variants=[
"""เด็ก 12 ปี Caroli จำกัดเฉพาะกลีบซ้าย cholangitis ซ้ำ → left hepatectomy""",
"""วัยรุ่น Caroli ม้ามโต เกล็ดเลือดต่ำ มี varices → Caroli syndrome ประเมิน liver transplant""",
"""เด็กไตโตสองข้างจาก ARPKD เริ่มมีไข้ ALP สูง → ตรวจ MRCP หา Caroli""",
"""เด็ก Caroli มีไข้ หนาวสั่น เหลือง → IV antibiotic ครอบคลุม gram-negative และ anaerobe ก่อน"""])

# ---------- 76 ----------
if want(76): mk(Q, 76, [31],
stem="""A 4-year-old girl has had intermittent jaundice and colicky right upper abdominal pain for 3 months. Ultrasonography shows a 4-cm cystic dilatation of the common bile duct. Which additional finding completes the classic triad of this condition?""",
opts=["High fever with shaking chills",
"Right upper quadrant mass",
"Acholic stools",
"Palpable flank mass",
"Stools resembling currant jelly"],
interp="""เด็กหญิง 4 ปี เหลืองเป็นพัก ๆ ปวดท้องขวาบน US พบ CBD โป่ง = choledochal cyst → ถามองค์ประกอบที่สามของ classic triad ต้องรู้ว่า triad คือ jaundice + abdominal pain + RUQ mass และส่วนใหญ่มาไม่ครบ""",
why="""<b>Classic triad ของ choledochal cyst = jaundice + abdominal pain + RUQ mass</b> — ก้อนคือถุงท่อน้ำดีที่โป่งคลำได้ใต้ชายโครงขวา · triad <b>ครบพบส่วนน้อย</b> (ผู้ใหญ่ ~10–20% เด็กพบบ่อยกว่าแต่ยังไม่ใช่ส่วนใหญ่) จึงห้ามรอให้ครบก่อนนึกถึงโรค · รูปแบบตามอายุ: <b>ทารก</b> มักมาด้วยเหลือง อุจจาระซีด และก้อน คล้าย BA · <b>เด็กโต</b> มักปวดท้องเป็นพัก ๆ จาก cholangitis หรือ <b>pancreatitis</b> · บางรายพบจาก prenatal US ก่อนมีอาการ · เหลืองเป็นแบบ obstructive (DB สูง) จากตะกอนหรือ protein plug อุดเป็นครั้งคราว อาการจึงขึ้น ๆ ลง ๆ · ต่างจาก Charcot triad (ไข้ ปวดท้องขวาบน เหลือง) ของ cholangitis · สไลด์หน้า 31 <b>"Classic triad – Jaundice, Abdominal pain, and Right upper quadrant mass"</b> ลายมือไฟล์ 79 <b>"(ไม่ครบ)"</b>""",
wrong={
"A":"""ไข้หนาวสั่น + ปวดท้องขวาบน + เหลือง คือ <b>Charcot triad</b> ของ acute cholangitis — เป็นภาวะแทรกซ้อนของ choledochal cyst ได้ แต่ไม่ใช่ classic triad ของตัวโรค · จะถูกถ้าหญิง 50 ปีปวดท้องขวาบน เหลือง US พบนิ่วอุด CBD (acute cholangitis)""",
"C":"""อุจจาระซีดเกิดเมื่อน้ำดีลงลำไส้ไม่ได้ — พบใน choledochal cyst ทารกได้ แต่ไม่ใช่องค์ประกอบของ classic triad · จะถูกถ้าทารก 6 สัปดาห์เหลืองนานและปัสสาวะสีเข้ม สงสัย BA (triad: เหลือง ปัสสาวะเข้ม อุจจาระซีด)""",
"D":"""ก้อนที่สีข้างร่วมกับปวดสีข้างและปัสสาวะเป็นเลือดคือ classic triad ของ renal cell carcinoma — ก้อนของ choledochal cyst อยู่ใต้ชายโครงขวา ไม่ใช่สีข้าง · จะถูกถ้าชาย 60 ปีปัสสาวะเป็นเลือดไม่ปวด และปวดสีข้างซ้าย CT พบก้อนที่ไตซ้าย""",
"E":"""อุจจาระสีแยมลูกเกด (currant jelly) ร่วมกับปวดท้องเป็นพักและก้อนรูปไส้กรอกคือ triad ของ intussusception · จะถูกถ้าเด็ก 9 เดือนร้องกวนเป็นพัก ๆ ขาพับเข้าท้อง คลำได้ก้อนรูปไส้กรอกที่ท้องขวาบน US เห็น target sign"""},
trap="""จำ Charcot triad ของ cholangitis (ไข้ ปวด เหลือง) แล้วตอบไข้ — triad ของ choledochal cyst ใช้ 'ก้อน' แทน 'ไข้' · และส่วนใหญ่มาไม่ครบ อย่ารอให้คลำได้ก้อนก่อนส่ง US""",
summary=[
"""<b>Classic triad = jaundice + abdominal pain + RUQ mass</b>""",
"""<b>ครบทั้งสามพบส่วนน้อย</b> (ผู้ใหญ่ ~10–20%) — ลายมือไฟล์ 79 "{ ไม่ค่อยมีครบ.\"""",
"""ทารก: เหลือง อุจจาระซีด ก้อน คล้าย BA · เด็กโต: ปวดท้องเป็นพัก ๆ""",
"""แทรกซ้อนที่พาให้มา: <b>cholangitis, pancreatitis</b> · ตับผิดปกติ coagulopathy portal hypertension""",
"""prenatal US พบถุงได้ก่อนมีอาการ""",
"""Charcot triad (ไข้ ปวด เหลือง) = cholangitis ≠ classic triad ของ choledochal cyst"""],
opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงตัวพิมพ์สไลด์หน้า 31 ที่ทั้งสองไฟล์ไฮไลต์ และไฟล์ 79 วงรอบสามคำพร้อมลายมือ '(ไม่ครบ)' · ตรงกับ Holcomb and Ashcraft 7e (2020) ว่า triad ครบพบส่วนน้อย ตัวเลขสัดส่วนต่างกันตามรายงานและอายุ""",
mnemonic="""<b>'เหลือง ปวด ก้อน — Cyst ใช้ก้อน Cholangitis ใช้ไข้'</b>""",
guide=G_CC,
variants=[
"""ทารก 5 สัปดาห์เหลือง อุจจาระซีด คลำได้ก้อนใต้ชายโครงขวา → US แยก choledochal cyst จาก BA""",
"""เด็ก 6 ปีปวดท้องเป็นพัก ๆ lipase สูง ไม่เหลือง ไม่มีก้อน → ยังต้อง US หา choledochal cyst""",
"""เด็กหญิง 5 ปีคลำได้ก้อนใต้ชายโครงขวาอย่างเดียว ไม่ปวดไม่เหลือง → US ก่อน ไม่ด่วนสรุปว่าเป็นก้อนไต"""])

# ---------- 77 ----------
if want(77): mk(Q, 77, [31],
stem="""A 4-year-old girl is admitted with her third episode of acute pancreatitis in 1 year, with serum lipase 6 times the upper limit of normal. She takes no medications, has no history of trauma, and her triglyceride and calcium levels are normal. Between episodes she has had transient jaundice, and 2 months ago she was treated for fever with jaundice. Her complete blood count is normal, and there is no family history of pancreatitis. Which underlying condition is most likely?""",
opts=["Choledochal cyst", "Hereditary pancreatitis", "Pancreas divisum", "Hemolytic pigment gallstones", "Biliary ascariasis"],
interp="""เด็กหญิง 4 ปี pancreatitis ซ้ำ 3 ครั้ง ร่วมเหลืองเป็นพักและเคยมีไข้กับเหลือง ไม่มียา trauma CBC ปกติ → ถามโรคพื้นฐาน ต้องรู้ว่า pancreatitis + cholangitis ในเด็กชี้ choledochal cyst""",
why="""Pancreatitis ในเด็กต่างจากผู้ใหญ่: สาเหตุหลักคือ<b>ความผิดปกติทางกายวิภาคของท่อ</b> พันธุกรรม ยา trauma และนิ่ว ไม่ใช่สุรา · เมื่อ pancreatitis ซ้ำ<b>มาพร้อมอาการท่อน้ำดีอุด</b> (เหลืองเป็นพัก) และ<b>ไข้ร่วมเหลือง = cholangitis</b> ต้องนึกถึง <b>choledochal cyst</b> ก่อน · กลไก: <b>APBDU</b> ทำให้มี long common channel น้ำดีและน้ำย่อยไหลย้อนถึงกัน และ <b>protein plug</b> หรือตะกอนในทางร่วมอุดเป็นครั้งคราว → pancreatitis ร่วม cholestasis ที่ขึ้น ๆ ลง ๆ ส่วนน้ำดีค้างในถุง → cholangitis · ข้อมูลในโจทย์ตัดสาเหตุอื่น: CBC ปกติ (ไม่มี hemolysis) ไม่มีประวัติครอบครัว · ตรวจต่อ: <b>US ก่อน</b> แล้ว <b>MRCP</b> ดูถุงและรอยต่อท่อ · cyst excision + Roux-en-Y HJ หยุด pancreatitis ซ้ำได้ · สไลด์หน้า 31 <b>"Cholangitis, Pancreatitis"</b>""",
wrong={
"B":"""Hereditary pancreatitis (PRSS1, SPINK1, CFTR) เป็นสาเหตุสำคัญของ pancreatitis ซ้ำในเด็ก แต่ไม่ก่อ cholangitis และมักมีประวัติครอบครัว · จะถูกถ้าเด็ก 6 ปี pancreatitis ซ้ำ บิดาและปู่เป็นเหมือนกัน ท่อน้ำดีปกติ ตรวจพบ PRSS1 mutation""",
"C":"""Pancreas divisum ให้น้ำย่อยส่วนใหญ่ระบายผ่าน minor papilla ที่แคบ → pancreatitis ซ้ำได้ แต่ไม่เกี่ยวท่อน้ำดี จึงไม่มี cholangitis · จะถูกถ้าเด็ก 10 ปี pancreatitis ซ้ำ ไม่เคยเหลือง MRCP เห็น dorsal duct แยกระบายผ่าน minor papilla""",
"D":"""นิ่วสีดำจาก hemolysis (spherocytosis, thalassemia) ทำให้ทั้ง pancreatitis และ cholangitis ในเด็กได้ — แต่โจทย์ CBC ปกติ · จะถูกถ้าเด็ก 8 ปีเป็น β-thalassemia/HbE ซีด ม้ามโต ปวดท้องขวาบน lipase สูง US พบนิ่วหลายก้อนใน GB และ CBD""",
"E":"""พยาธิไส้เดือนไชเข้า ampulla ทำให้ pancreatitis และ cholangitis ได้ในถิ่นสุขอนามัยต่ำ แต่ไม่ใช่โรคพื้นฐานของท่อ · จะถูกถ้าเด็ก 7 ปีในชนบทเคยถ่ายพยาธิไส้เดือนออกมา ปวดท้องขวาบน lipase สูง US เห็นโครงสร้างยาวเป็นท่อขนานใน CBD"""},
trap="""เห็น pancreatitis ซ้ำในเด็กแล้วนึกถึงพันธุกรรมหรือ pancreas divisum อย่างเดียว — ตัวชี้คืออาการท่อน้ำดีร่วม (เหลืองเป็นพัก ไข้ร่วมเหลือง) = ปัญหาที่รอยต่อท่อน้ำดีกับตับอ่อน → choledochal cyst""",
summary=[
"""<b>Pancreatitis ซ้ำ + cholestasis หรือ cholangitis ในเด็ก → นึกถึง choledochal cyst</b>""",
"""กลไก: <b>APBDU</b> long common channel · <b>protein plug</b> อุดเป็นครั้งคราว · น้ำดีค้างในถุง""",
"""สาเหตุ pancreatitis เด็ก: กายวิภาคท่อ · พันธุกรรม (PRSS1, SPINK1, CFTR) · ยา · trauma · นิ่ว""",
"""Pancreas divisum และ hereditary pancreatitis → pancreatitis แต่ไม่มี cholangitis""",
"""ตรวจ: <b>US ก่อน → MRCP</b> ดูถุงและรอยต่อท่อ""",
"""รักษาที่ต้นเหตุ: cyst excision + Roux-en-Y HJ หยุดการอักเสบซ้ำ"""],
opinion="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 31 ให้ cholangitis และ pancreatitis เป็นอาการนำ ไฮไลต์ทั้งไฟล์ 78 และ 79 · INSPPIRE (JAMA Pediatr 2016) พบความผิดปกติทางกายวิภาคของท่อเป็นปัจจัยเสี่ยงสำคัญของ pancreatitis ซ้ำในเด็ก · MRCP ปกติจึงตรวจพันธุกรรมต่อ""",
mnemonic="""<b>'ตับอ่อนอักเสบซ้ำ + เหลือง = ดูรอยต่อท่อ'</b>""",
guide=G_CC+"""; Kumar S et al. Risk factors associated with pediatric acute recurrent and chronic pancreatitis: lessons from INSPPIRE. JAMA Pediatr 2016;170:562–569""",
variants=[
"""เด็ก 7 ปีหลังตัด choledochal cyst ยัง pancreatitis ซ้ำ → สงสัยถุงส่วนปลายในตับอ่อนเหลือ ทำ MRCP ดู intrapancreatic remnant""",
"""เด็ก 5 ปี pancreatitis ครั้งแรก US พบ CBD โป่ง → รักษา pancreatitis ให้สงบก่อน แล้วผ่าตัด elective""",
"""เด็ก 3 ปีมีไข้ เหลือง ปวดท้อง US พบ CBD โป่งมีตะกอน → cholangitis ให้ IV antibiotic ก่อน ผ่าตัดเมื่อสงบ"""])

# ---------- 78 ----------
if want(78): mk(Q, 78, [31],
stem="""A 3-year-old girl has intermittent jaundice and a right upper quadrant mass. What is the initial imaging study?""",
opts=["Magnetic resonance cholangiopancreatography",
"Contrast-enhanced computed tomography",
"Endoscopic retrograde cholangiopancreatography",
"Abdominal ultrasonography",
"Plain abdominal radiography"],
interp="""เด็กหญิง 3 ปีเหลืองเป็นพักร่วมก้อนใต้ชายโครงขวา สงสัยโรคท่อน้ำดีโป่ง → ถามภาพถ่ายชิ้นแรก ต้องรู้หลักเลือกในเด็ก: ไม่มีรังสี ไม่ต้องดมยา ให้ข้อมูลพอเริ่มต้น""",
why="""<b>Ultrasonography เป็น first-line</b> ในเด็กเหลืองร่วมก้อนใต้ชายโครงขวา เพราะ<b>ไม่มีรังสี ไม่ต้องดมยา ทำข้างเตียงได้ ราคาถูก</b> และให้ข้อมูลพอเริ่มต้น: ท่อนอกตับโป่งเป็นถุงหรือกระสวย ขนาด ท่อในตับ ตะกอนหรือนิ่ว ถุงน้ำดี และแยกจากก้อนอื่น (ไต hepatoblastoma neuroblastoma) · ใช้ติดตามถุงที่พบตั้งแต่ prenatal ได้ · ข้อจำกัดคือเห็นรอยต่อท่อตับอ่อน (APBDU) และท่อในตับไม่ละเอียด จึงตามด้วย <b>MRCP</b> เพื่อวางแผนผ่าตัด · CT มีรังสี · ERCP invasive ต้องดมยา เสี่ยง pancreatitis เก็บไว้ทำหัตถการ · plain film ไม่เห็นท่อน้ำดี · สไลด์หน้า 31 ลายมือไฟล์ 78 <b>"1st"</b> ลายมือไฟล์ 79 <b>"1st ∵ ped."</b>""",
wrong={
"A":"""MRCP เห็นท่อน้ำดีและรอยต่อท่อตับอ่อนชัดที่สุดโดยไม่มีรังสี แต่ใช้เวลานาน เด็กเล็กต้องดมยา และรอคิว จึงเป็นขั้นที่สองหลัง US · จะถูกถ้าเด็ก 3 ปีที่ US ยืนยัน CBD โป่งแล้ว และศัลยแพทย์ต้องการเห็นรอยต่อท่อตับอ่อนก่อนผ่าตัด""",
"B":"""CT เห็นถุงและอวัยวะรอบข้างได้ แต่มีรังสี และเห็นรอยต่อท่อไม่ดีเท่า MRCP — ไม่ใช่ชิ้นแรกในเด็กที่สงสัยโรคท่อน้ำดี · จะถูกถ้าเด็ก 10 ปีหลังรถชน hemodynamic คงที่ มีรอยเข็มขัดนิรภัยที่ท้อง AST ALT สูง""",
"C":"""ERCP เห็นรอยต่อท่อชัดและทำหัตถการได้ แต่ invasive ต้องดมยา มีรังสี เสี่ยง pancreatitis และ cholangitis · ไม่มีสถานการณ์ใดที่ ERCP เป็นภาพชิ้นแรก เพราะต้องมี US หรือ MRCP นำก่อนเพื่อเลือกรายที่ต้องทำหัตถการ""",
"E":"""ภาพรังสีช่องท้องธรรมดาไม่เห็นท่อน้ำดีหรือถุงน้ำ บอกได้แค่เงาก้อนดันลำไส้ · จะถูกถ้าทารกคลอดก่อนกำหนด 10 วันท้องอืด ถ่ายเป็นเลือด สงสัย NEC → AXR หา pneumatosis intestinalis"""},
trap="""คิดว่าต้องได้ภาพละเอียดที่สุด (MRCP) ตั้งแต่แรก — คำถาม 'initial' ในเด็กให้เลือกสิ่งที่ปลอดภัย ไม่มีรังสี ไม่ต้องดมยา = US · MRCP เป็นขั้นที่สองเพื่อวางแผนผ่าตัด""",
summary=[
"""<b>US = first-line</b> ในเด็กสงสัย choledochal cyst — ไม่มีรังสี ไม่ต้องดมยา""",
"""US เห็น: ถุงนอกตับ ขนาด ท่อในตับ ตะกอน นิ่ว ถุงน้ำดี และแยกก้อนอื่น""",
"""ขั้นที่สอง: <b>MRCP</b> ไม่มีรังสี แต่รอนาน เด็กเล็กต้องดมยา — ดูรอยต่อท่อ""",
"""CT มีรังสี · ERCP invasive เสี่ยง pancreatitis เก็บไว้ทำหัตถการ""",
"""Prenatal US พบถุงได้ → US ซ้ำหลังคลอด""",
"""ลายมือไฟล์ 79 สไลด์หน้า 31 "1st ∵ ped." · ไฟล์ 78 "1st\""""],
opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือทั้งสองไฟล์เขียน '1st' ท้าย Ultrasound และไฟล์ 79 ให้เหตุผลว่าเป็นเด็ก ตรง Holcomb and Ashcraft 7e (2020) และหลัก ALARA · ลายมือไฟล์ 79 เขียน '2nd' สองตำแหน่ง (ระวัง rad. กับ No rad.) ปัจจุบันเลือก MRCP ก่อน CT""",
mnemonic="""<b>'เด็กเริ่มด้วยเสียง (US) ก่อนแม่เหล็ก (MRCP)'</b>""",
guide=G_CC,
variants=[
"""ทารกแรกเกิดที่ prenatal US เห็นถุงใต้ตับ ไม่เหลือง → US ซ้ำในสัปดาห์แรก แล้ว MRCP ก่อนผ่าตัด""",
"""เด็ก 5 ปี lipase สูงซ้ำ US ท่อน้ำดีปกติ → MRCP หา APBDU ที่ไม่มีถุง""",
"""เด็ก 2 ปีก้อนท้องขวาบน US เห็นก้อนเนื้อตันในตับ ไม่ใช่ถุงท่อน้ำดี → ส่ง AFP และ imaging แนว hepatoblastoma"""])

# ---------- 79 ----------
if want(79): mk(Q, 79, [31, 32],
stem="""A 6-year-old girl has ultrasonography showing a 5-cm fusiform dilatation of the common bile duct. Before excision, the surgeon wants to define the intrahepatic ducts and the pancreaticobiliary junction without ionizing radiation or an invasive procedure. Which study is most appropriate?""",
opts=["Endoscopic retrograde cholangiopancreatography",
"Contrast-enhanced abdominal computed tomography",
"Hepatobiliary iminodiacetic acid scan",
"Percutaneous transhepatic cholangiography",
"Magnetic resonance cholangiopancreatography"],
interp="""เด็ก 6 ปี US พบ CBD โป่งรูปกระสวย 5 cm ศัลยแพทย์ต้องการเห็นท่อในตับและรอยต่อท่อตับอ่อนก่อนผ่าตัด โดยไม่มีรังสีและไม่ invasive → ถามการตรวจที่เหมาะสม ต้องรู้ข้อดีข้อจำกัดของแต่ละวิธี""",
why="""หลัง US ยืนยันถุง ต้องได้<b>แผนที่ท่อน้ำดีทั้งระบบ</b>ก่อนผ่าตัด: ขอบเขตถุง ท่อในตับโป่งด้วยไหม (แยก I จาก IVa) นิ่ว และ<b>รอยต่อท่อน้ำดีกับท่อตับอ่อน (APBDU, long common channel)</b> ซึ่งบอกว่าต้องเลาะส่วนปลายลงไปแค่ไหนโดยไม่ทำลาย pancreatic duct · <b>MRCP</b> ใช้ heavily T2-weighted ให้ของเหลวในท่อสว่าง เห็นท่อทั้งสองโดย<b>ไม่ฉีดสี ไม่มีรังสี ไม่ invasive</b> = <b>preferred</b> · ข้อจำกัด: ใช้เวลานาน รอคิว เด็กเล็กต้อง sedation หรือดมยา ท่อเล็กในทารกอาจเห็นไม่ชัด → เสริมด้วย intraoperative cholangiography · ERCP และ PTC เห็นละเอียดแต่ invasive และมีรังสี · CT มีรังสี · HIDA ไม่ให้กายวิภาคละเอียด · สไลด์หน้า 31 ลายมือไฟล์ 79 <b>"(prefer - rad แต่รอนาน)"</b> ลายมือไฟล์ 78 <b>"คิวนาน"</b>""",
wrong={
"A":"""ERCP ฉีดสีย้อนผ่าน ampulla เห็นรอยต่อท่อชัดที่สุด แต่ invasive ต้องดมยา มีรังสี เสี่ยง pancreatitis และ cholangitis · จะถูกถ้าเด็ก 12 ปี MRCP สงสัย choledochocele และต้องการทั้งยืนยันและทำ endoscopic sphincterotomy ในครั้งเดียว""",
"B":"""CT เห็นถุงและอวัยวะรอบข้าง แต่มีรังสี และเห็นท่อตับอ่อนกับรอยต่อไม่ดีเท่า MRCP · จะถูกถ้าเด็ก 8 ปีหลังตัดถุง 5 วัน ไข้สูง ปวดท้อง สงสัยรอยต่อรั่วเป็น collection หลายตำแหน่ง ต้องการวางแผนเจาะระบาย""",
"C":"""HIDA scan ดูการขับน้ำดีลงลำไส้ ใช้สารกัมมันตรังสี ไม่ให้รายละเอียดกายวิภาคหรือรอยต่อท่อ · จะถูกถ้าทารก 6 สัปดาห์ cholestasis US ไม่เห็น triangular cord ต้องการดูว่าน้ำดีลงลำไส้ได้ไหมเพื่อตัด BA""",
"D":"""PTC แทงเข็มผ่านตับเข้าท่อในตับที่ขยาย ฉีดสีและระบายได้ — invasive มีรังสี เสี่ยงเลือดออก ใช้เมื่อต้องระบาย · จะถูกถ้าชาย 70 ปี hilar cholangiocarcinoma ท่อในตับขยาย มี cholangitis ต้องการทั้งภาพและระบายท่อ"""},
trap="""เลือก ERCP เพราะเห็นรอยต่อท่อชัดที่สุด หรือ CT เพราะเร็ว — โจทย์ตั้งเงื่อนไข ไม่มีรังสี + ไม่ invasive → MRCP · ERCP เก็บไว้เมื่อจะทำหัตถการ""",
summary=[
"""<b>MRCP = preferred</b> ก่อนผ่าตัด: เห็นท่อในตับ ถุง และรอยต่อท่อตับอ่อน โดยไม่มีรังสี ไม่ invasive""",
"""สิ่งที่ต้องรู้ก่อนตัด: type (I หรือ IVa) · นิ่ว · APBDU และความยาว common channel""",
"""ข้อจำกัด: รอนาน คิวนาน เด็กเล็กต้อง sedation · ทารกท่อเล็กเห็นไม่ชัด → intraoperative cholangiography เสริม""",
"""ERCP, PTC: invasive + รังสี ใช้เมื่อต้องทำหัตถการ · CT มีรังสี""",
"""ลำดับ: US (1st) → MRCP (2nd)""",
"""สไลด์หน้า 32 ชิ้นเนื้อจริง ลายมือไฟล์ 79 "dilated CBD" ต่อกับ "GB" — ขอบเขตที่ MRCP ต้องบอกก่อนตัด"""],
opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 31 ไฟล์ 79 ไฮไลต์ MRCP พร้อมลายมือ prefer และไม่มีรังสี ไฟล์ 78 เขียน 'คิวนาน' ตรง Holcomb and Ashcraft 7e (2020) · ข้อสังเกต: ทารกเล็ก MRCP อาจเห็นรอยต่อท่อไม่ครบ จึงมักทำ intraoperative cholangiography เสริม""",
mnemonic="""<b>'MRCP = Map ท่อ ไม่มีรังสี แต่ต้องรอ'</b>""",
guide=G_CC,
variants=[
"""เด็ก 2 ปีต้องทำ MRCP แต่ไม่อยู่นิ่ง → นัด sedation หรือดมยาสั้นเพื่อทำ MRCP""",
"""เด็ก 8 ปี MRCP เห็นท่อในตับโป่งเป็นถุงร่วม CBD → วางแผนแบบ IVa และติดตามถุงในตับหลังผ่าตัด""",
"""ทารก 2 เดือน MRCP เห็นรอยต่อท่อไม่ชัด → intraoperative cholangiography ก่อนตัดส่วนปลายถุง"""])

# ---------- 80 ----------
if want(80): mk(Q, 80, [32, 33],
stem="""A 5-year-old girl has a Todani type I choledochal cyst confirmed on MRCP. An episode of cholangitis has resolved with intravenous antibiotics. What is the definitive operation?""",
opts=["Cyst excision with cholecystectomy and Roux-en-Y hepaticojejunostomy",
"Kasai portoenterostomy at the porta hepatis with a Roux-en-Y limb",
"Roux-en-Y cystojejunostomy leaving the cyst wall and gallbladder in place",
"Endoscopic unroofing of the cyst with biliary sphincterotomy",
"Left hepatectomy including the dilated segmental bile ducts"],
interp="""เด็กหญิง 5 ปี choledochal cyst Todani I ยืนยันด้วย MRCP cholangitis สงบแล้ว → ถามการผ่าตัด definitive ต้องรู้ว่าต้องตัดถุงทั้งหมด + cholecystectomy + Roux-en-Y HJ เพราะเสี่ยงมะเร็ง""",
why="""เป้าหมาย definitive คือ<b>เอาเยื่อบุที่เสี่ยงมะเร็งออกทั้งหมด</b>และ<b>แยกทางน้ำดีออกจากทางน้ำย่อยตับอ่อน</b>: (1) <b>ตัดถุงทั้งหมด</b>ตั้งแต่ใต้ hepatic duct bifurcation ลงถึงรอยต่อกับท่อตับอ่อน (ระวัง pancreatic duct) (2) <b>cholecystectomy</b> เพราะถุงน้ำดีสัมผัส pancreatic reflux และเสี่ยงมะเร็ง (3) ต่อท่อตับกับ <b>Roux-en-Y jejunal limb (hepaticojejunostomy)</b> ให้น้ำดีลงลำไส้โดยอาหารไม่ไหลย้อน · ทำแบบ elective หลัง cholangitis สงบ เปิดหรือ laparoscopic ได้ · <b>internal drainage (cystoduodenostomy, cystojejunostomy) เลิกใช้</b> เพราะ cholangitis นิ่ว และมะเร็งในถุงที่เหลือสูง · หลังผ่าต้อง<b>ติดตามระยะยาว</b> (รอยต่อตีบ นิ่วในตับ มะเร็งในส่วนที่เหลือ) · สไลด์หน้า 33 <b>"Resection of the extrahepatic biliary tree and cholecystectomy with hepaticoenterostomy"</b>""",
wrong={
"B":"""Kasai ตัดพังผืดที่ porta hepatis เย็บ Roux loop กับ portal plate ใช้เมื่อไม่มีท่อนอกตับ — choledochal cyst มีท่อตับให้ต่อแบบ duct-to-mucosa · จะถูกถ้าทารก 6 สัปดาห์อุจจาระซีด IOC ไม่เห็นท่อนอกตับ""",
"C":"""ระบายถุงเข้าลำไส้โดยทิ้งถุงไว้เคยใช้ในอดีต แต่ทิ้งเยื่อบุที่เสี่ยงมะเร็ง cholangitis นิ่ว และมะเร็งสูง · ไม่มีสถานการณ์ใดที่เป็น definitive operation ในปัจจุบัน เพราะ type I เอาถุงออกได้ รายวิกฤติใช้ external drainage ชั่วคราว""",
"D":"""Endoscopic unroofing + sphincterotomy ใช้กับ choledochocele (type III) ที่ถุงอยู่ในผนัง duodenum — type I อยู่นอกลำไส้ ส่องกล้องไม่ถึง · จะถูกถ้าหญิง 30 ปี pancreatitis ซ้ำ MRCP พบถุงที่ปลาย CBD นูนเข้า duodenum ท่อเหนือขึ้นไปปกติ""",
"E":"""Hepatectomy ใช้กับถุงในตับที่จำกัดกลีบ เช่น Caroli — type I ไม่มีถุงในตับ · จะถูกถ้าเด็ก 12 ปี Caroli ถุงในตับเฉพาะกลีบซ้าย cholangitis ซ้ำ CBD ขนาดปกติ"""},
trap="""เห็นลายมือ 'คล้าย Kasai' แล้วตอบ Kasai หรือเลือกระบายถุงเพราะง่ายกว่า — choledochal cyst ต้อง 'ตัดถุงออก' + cholecystectomy + HJ · Kasai ต่อที่ porta hepatis สำหรับ BA""",
summary=[
"""<b>Type I definitive = cyst excision + cholecystectomy + Roux-en-Y hepaticojejunostomy</b>""",
"""ตัดถุงจากใต้ bifurcation ถึงรอยต่อท่อตับอ่อน — ระวัง pancreatic duct""",
"""<b>ห้าม internal drainage</b> (cystoduodenostomy, cystojejunostomy): cholangitis นิ่ว มะเร็งสูง""",
"""cholangitis → antibiotic ให้สงบก่อน แล้วผ่าตัด elective""",
"""ติดตามระยะยาว: รอยต่อตีบ นิ่วในตับ มะเร็งในส่วนที่เหลือ — ลายมือไฟล์ 79 "(อาจมี remnant)\"""",
"""ต่างจาก Kasai: HJ ต่อท่อกับ mucosa · Kasai ต่อ Roux loop กับ portal plate หลังตัดพังผืด""",
"""สไลด์หน้า 32 ชิ้นเนื้อ GB ต่อกับ dilated CBD ที่ตัดออกเป็นชิ้นเดียว"""],
opinion="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงสไลด์หน้า 33 ที่สองไฟล์ไฮไลต์ และ Holcomb and Ashcraft 7e (2020) · ลายมือไฟล์ 79 '~ Kasai + cholecystec.' และ 'คล้าย Kasai' หมายถึงใช้ Roux loop เหมือนกัน ไม่ใช่ทำ Kasai · hepaticoduodenostomy ใช้ได้แต่ bile reflux มากกว่า""",
mnemonic="""<b>'ตัด-ตัด-ต่อ'</b> — ตัดถุง · ตัดถุงน้ำดี · ต่อ Roux-en-Y HJ""",
guide=G_CC+"""; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery""",
variants=[
"""ทารก 2 เดือน prenatal Dx choledochal cyst ไม่มีอาการ → ผ่าตัด excision แบบ elective ภายในขวบปีแรก""",
"""เด็กมีถุงทะลุ น้ำดีในช่องท้อง sepsis → external drainage ชั่วคราว แล้วค่อยตัดถุงเมื่อพร้อม""",
"""ผู้ใหญ่ 10 ปีหลัง HJ ไข้ เหลือง MRCP พบรอยต่อตีบและนิ่วในตับ → แก้รอยต่อ revision HJ หรือขยายผ่าน PTBD"""])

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
_fx(Q, 73, 'opinion', "ลายมือไฟล์ 78 และไฟล์ 79 'pancreatobiliary junction. abn.' ตรงกัน", "ลายมือไฟล์ 79 'pancreatobiliary junction. abn.' ตรงกับไฟล์ 78")
_fx(Q, 78, 'opinion', "เขียน '1st' ท้าย Ultrasound", "เขียน '1st' ที่บรรทัด Ultrasound")
save(Q, OUT)
