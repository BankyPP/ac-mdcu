"""Flashcard Subspe Sx 2 ชุด (เครื่องมือ + ไหมเย็บ) จาก 4 ไฟล์: สรุป Surgical instrument (6 หน้า) · R04 OSCE + MEQ (2) · R03 Surgical Tools, Suture · R03 Surgical instruments (ผู้ใช้สั่ง 27 ธ.ค. 2026 19:10)
python3 parts/flash/subspe_tools.py → เขียนบล็อก FLASH.push(...) ท้าย site/flash_data.js
บรรทัด I: ชื่อหลัก | ชื่ออื่น ; | รูป (r=r04_q, f=fsi_, n=fs2_, s=fs3_) | กลุ่ม | ตระกูล (ห้ามเป็นช้อยหลอกกันในข้อถามการใช้) | ใช้ทำอะไร ; | จุดสังเกต
บรรทัด S: ชื่อการค้า | ชื่อการค้าอื่น | generic | ns | filament | absorb | รูป | ใช้ทำอะไร ;"""
import json,os,re
G=['Clamps','Tissue forceps','Scissors · Blade','Retractors','Needle · Staple · Energy','Laparoscopic','Tubes · Drains','Scopes','Wound care','Ostomy care','อื่น ๆ (ไม่มีรูปในไฟล์)']
I='''
Mosquito clamp | Halsted mosquito clamp ; Mosquito hemostat | f:mosquito n:mosquito n:mosq4 | 0 | hemo | Clamp small vessels for hemostasis (หนีบหลอดเลือดเล็กเพื่อห้ามเลือด) | เล็กสุดในกลุ่ม
Crile hemostat | Crile clamp | f:crile s:crile | 0 | hemo | Clamp small to medium vessels for hemostasis (หนีบหลอดเลือดเล็ก–กลางเพื่อห้ามเลือด) | ร่องขวางตลอดปาก
Arterial clamp | Kelly clamp ; Kelly hemostat ; Curved Rochester clamp | n:kelly4 n:arterial f:kelly s:kelly | 0 | hemo | Clamp medium to large vessels for hemostasis (หนีบหลอดเลือดขนาดกลาง–ใหญ่เพื่อห้ามเลือด) | ร่องขวางครึ่งปาก
Rochester hemostat | Rochester-Péan clamp ; Straight Rochester clamp | f:rochester s:rochester | 0 | hemo | Clamp large bleeding vessels (หนีบหลอดเลือดใหญ่ที่เลือดออก) | ใหญ่กว่า Kelly ร่องตลอดปาก
Tonsil clamp | Schnidt clamp ; Burlisher clamp | f:tonsil n:tonsil s:tonsil | 0 | hemo | Clamp small deep vessels (หนีบหลอดเลือดเล็กที่อยู่ลึก) ; Tonsillectomy (ผ่าตัดทอนซิล) | ก้านยาว ปลายโค้งเล็กน้อย
Right angle clamp | Mixter clamp | f:mixter n:rightangle s:rightangle | 0 | hemo | Dissect around deep vessels or ducts (เลาะรอบหลอดเลือดหรือท่อที่อยู่ลึก) ; Pass a ligature around a vessel (คล้องไหมไปผูก) | ปลายงอฉาก
Towel clamp | Backhaus towel clamp ; Backhaus towel clip | f:towel n:towel s:towel | 0 |  | Secure sterile drapes (หนีบยึดผ้า sterile ตอนปูผ้า) | ปลายแหลมโค้งเข้าหากัน
Allis tissue forceps | Allis clamp | r:allis n:allis f:allis s:allis | 1 | tis | Grasp breast tissue, lipoma and fascia (จับเนื้อเต้านม ก้อนไขมัน และ fascia) | ปลายมีฟันเล็กเรียงแถว = traumatic
Babcock clamp | Babcock forceps ; Intestinal tissue forceps | r:babcock n:babcock f:babcock s:babcock | 1 | tis | Atraumatically grasp bowel, appendix and fallopian tube (จับลำไส้ ไส้ติ่ง ท่อนำไข่ โดยไม่ช้ำ) | ปลายเป็นห่วง ไม่มีฟัน = atraumatic
Kocher clamp | Ochsner clamp | r:kocher n:kocher f:kocher s:kocher | 1 | tis | Firmly grasp fascia or tough tissue (จับ fascia หรือเนื้อเหนียวให้แน่น) ; Clamp tissue to be resected (หนีบเนื้อที่จะตัดออก) | ฟันแหลมที่ปลาย = traumatic
Sponge holder | Sponge forceps ; Sponge-holding forceps | r:sponge n:sponge f:sponge s:sponge | 1 |  | Hold gauze to paint the skin before surgery (จับ gauze หรือสำลีทายาฆ่าเชื้อก่อนผ่าตัด) ; Absorb blood and intra-abdominal fluid (ซับเลือดและน้ำในท้อง) | ปลายเป็นวงกลม
Tooth forceps | Toothed tissue forceps | r:tooth n:tooth f:tissue s:tooth | 1 | fcp | Grasp skin and fascia (จับผิวหนังและ fascia ซึ่งเป็นเนื้อเหนียวหนา) | ปลายมีเขี้ยว
Non-tooth forceps | Non-toothed tissue forceps ; Plain forceps ; Dressing forceps | n:nontooth s:nontooth | 1 | fcp | Handle delicate tissue, e.g. fat, muscle (จับเนื้อบอบบาง เช่น ไขมัน กล้ามเนื้อ) ; Hold cotton and gauze (หยิบสำลีและ gauze) | ปลายทู่ ไม่มีเขี้ยว
Adson forceps | Adson tissue forceps | r:adson f:adson s:adson | 1 | fcp | Handle skin edges in fine work, e.g. face (จับขอบผิวหนังงานละเอียด เช่น ใบหน้า) | ด้ามกว้าง ปลายเรียว · มีทั้งแบบ toothed และ non-toothed
DeBakey forceps | DeBakey vascular forceps | n:debakey s:debakey s:debakeytip | 1 | fcp | Atraumatically grasp vessels (จับหลอดเลือดโดยไม่ช้ำ) | ปลายยาว ร่องละเอียด = atraumatic
Needle holder | Needle driver ; Mayo-Hegar needle holder | r:needle n:needleh s:needleh | 4 |  | Hold the needle during suturing, 2/3 back from the tip (จับเข็มตอนเย็บแผล ที่ 2/3 จากปลายเข็ม) | ปากสั้นหนา · ด้ามเงิน = เข็มใหญ่ ลายหยาบ มีร่อง · ด้ามทอง = เข็มเล็ก (3-0) ลายถี่
Mayo scissors (straight) | Suture scissors | r:mayo n:mayo_s f:mayo s:mayost | 2 | sci | Cut sutures (ตัดไหม) | ปลายตรง ปากหนา ยาวพอ ๆ กับด้าม
Mayo scissors (curved) | Curved Mayo scissors | r:mayocv n:mayo_c s:mayocv | 2 | sci | Cut thick, tough tissue, e.g. fascia, tendon, muscle (ตัดเนื้อหนาเหนียว เช่น fascia เอ็น กล้ามเนื้อ) | ปลายโค้ง ปากหนา
Metzenbaum scissors | Metz | r:metz n:metz f:metzenbaum s:metz | 2 | sci | Cut and dissect delicate tissue, e.g. bowel, vessel, adhesion (ตัดและเลาะเนื้อบอบบาง เช่น ลำไส้ หลอดเลือด พังผืด) | ปากบาง สั้นกว่าด้ามมาก · มีทั้งปลายตรงและปลายโค้ง
Blade No. 10 | #10 blade | f:blade10 | 2 | bld | Long skin incision, e.g. laparotomy (กรีดผิวหนังแผลยาว เช่น เปิดหน้าท้อง) | คมโค้งใหญ่
Blade No. 11 | #11 blade | f:blade11 | 2 | bld | Stab or precise incision, e.g. I&D (แทงเจาะหรือกรีดจุดแม่นยำ เช่น กรีดระบายหนอง) | ปลายแหลม คมตรง
Blade No. 15 | #15 blade | f:blade15 | 2 | bld | Small, fine incision, e.g. face (กรีดแผลเล็กละเอียด เช่น ใบหน้า) | เหมือน 10 แต่เล็กกว่า
Volkmann curette | Bone curette | r:volkmann | 2 | | Scrape fibrous tissue and debris from bone (ขูด fibrous tissue และเศษเนื้อออกจากกระดูก) | ปลายรูปช้อน
Senn retractor | Senn | r:senn n:senn | 3 | ret | Retract small wounds (ถ่างแผลขนาดเล็ก) | ปลายหนึ่งเป็นส้อม อีกปลายแบน
Army-Navy retractor | US Army retractor | r:armynavy n:army f:armynavy | 3 | ret | Retract superficial wounds in minor procedures (ถ่างแผลตื้นในหัตถการเล็ก) | สองปลายแบน งอฉาก
Richardson retractor | Richardson | r:richardson n:richardson f:richardson s:richardson | 3 | ret | Retract the abdominal wall (ถ่างผนังหน้าท้อง) | ใบงอฉาก มีด้ามจับ
Deaver retractor | Deaver | r:deaver n:deaver f:deaver s:deaver | 3 | ret | Retract deep abdominal organs, e.g. liver in open cholecystectomy (รั้งอวัยวะลึกในช่องท้อง เช่น ตับตอนผ่าถุงน้ำดีแบบเปิด) | ใบโค้งใหญ่คล้ายเคียว
Malleable retractor | Abdominal spatula ; Ribbon retractor ; Malleable spatula | n:mall1 f:malleable s:malleable | 3 |  | Protect the bowel during abdominal closure (รองกันลำไส้ตอนเย็บปิดหน้าท้อง) | แผ่นแบน ดัดได้
Balfour retractor | Balfour self-retaining retractor | n:balfour f:balfour s:balfour | 3 | ret | Self-retaining exposure of the abdominal cavity (เปิดช่องท้องค้างไว้ ไม่ต้องมีคนดึง) | มีใบกลางและแขนสองข้าง
Thompson retractor | Thompson self-retaining retractor | n:thompson f:thompson | 3 | ret | Self-retaining exposure in major surgery, e.g. thoracic (เปิดแผลผ่าตัดใหญ่ค้างไว้ เช่น ช่องอก) | ยึดกับเตียงผ่าตัด
Tapered needle | Taper point needle ; Round needle | f:taper | 4 | ndl | Suture soft tissue, e.g. bowel (เย็บเนื้อนุ่ม เช่น ลำไส้) | หน้าตัดกลม
Cutting needle | Conventional cutting needle | f:cutting | 4 | ndl | Suture tough tissue, e.g. skin (เย็บเนื้อเหนียว เช่น ผิวหนัง) | หน้าตัดสามเหลี่ยม คมด้านในโค้ง
Skin stapler | Skin staple | n:staple | 4 | clo | Skin closure, e.g. abdominal surgical wound (เย็บปิดผิวหนังด้วยลวด เช่น แผลผ่าตัดช่องท้อง) | รูปในไฟล์คือตอนถอดลวด
Leukostrip | Steri-Strip ; Wound closure strip | n:strip | 4 | clo | Close clean, low-tension wounds, e.g. breast, thyroid (ปิดแผลสะอาดที่ไม่ตึง เช่น เต้านม ไทรอยด์) |
Linear stapler | TA stapler | f:linstapler | 4 | stp | Staple bowel closed in a straight line without cutting (เย็บปิดลำไส้เป็นแนวตรง ไม่ตัด) | ไม่มีใบมีด
Linear cutter | GIA stapler ; Linear cutting stapler | f:lincutter | 4 | stp | Cut and staple both edges in bowel resection and anastomosis (ตัดพร้อมเย็บปิดสองขอบ ใช้ตัดต่อลำไส้) | มีใบมีด
Hemoclip | Surgical clip ; Ligating clip | n:hemoclip f:clips | 4 | hemo | Ligate vessels or small ducts (หนีบปิดหลอดเลือดหรือท่อเล็กแทนการผูก) |
Electrocautery | Electrosurgical unit ; Bovie | n:cautery f:bovie | 4 | en | Cut tissue and coagulate bleeding with electricity (ตัดเนื้อและจี้ห้ามเลือดด้วยไฟฟ้า) | ปุ่มเหลือง = cut · ฟ้า = coag
Harmonic scalpel | Ultrasonic scalpel | f:harmonic | 4 | en | Cut and coagulate tissue with ultrasonic vibration (ตัดพร้อมห้ามเลือดด้วยแรงสั่น ultrasonic) |
Poole suction tube | Poole suction tip | f:poole s:poole | 4 | suc | Suction large amounts of intra-abdominal fluid (ดูดน้ำปริมาณมากในช่องท้อง) | มีรูรอบท่อ · ถอดปลอก = ดูดแรง ใช้ดูดเลือด · ใส่ปลอก = ดูดเบา ใช้ล้างท้อง · ดูดติดเนื้อห้ามดึง ให้ปลดสายยางก่อน
Yankauer suction tube | Yankauer suction tip | f:yankauer s:yankauer | 4 | suc | Suction surface blood or fluid, and the oral cavity (ดูดเลือดหรือน้ำตื้น ๆ และในช่องปาก) | ปลายโค้ง รูที่ปลาย
Vascular graft | Prosthetic graft ; Dacron graft | n:graft | 4 | | Bypass or replace a vessel, e.g. aneurysm repair (ต่อหรือแทนหลอดเลือด เช่น ซ่อมหลอดเลือดโป่งพอง) | ท่อลูกฟูก
Prolene mesh | Polypropylene mesh ; Hernia mesh | s:mesh | 4 |  | Hernioplasty (ซ่อมไส้เลื่อนโดยเสริมตาข่าย) | ตาข่ายสังเคราะห์ไม่ละลาย
Veress needle | Veress | n:veress | 5 | gas | Create pneumoperitoneum before trocar insertion (แทงเข้าช่องท้องแล้วใส่ gas ก่อนลง trocar) | ปลายมีสปริง
Trocar | Laparoscopic port ; Cannula | r:trocar n:trocar f:trocar | 5 | | Working port for laparoscopic instruments (เป็นช่องสอดเครื่องมือผ่าตัดผ่านกล้อง) ; Gas insufflation and specimen removal (ใส่ gas และนำชิ้นเนื้อออก) |
Insufflator | CO2 insufflator | f:insufflator | 5 | gas | Inject CO2 into the abdomen to create working space (เป่า CO2 เข้าช่องท้องให้มีที่ทำงาน) | จอบอกความดัน
Light source | Laparoscopic light source | f:lightsource | 5 | cam | Illuminate the field through a fiber optic cable (ส่งแสงผ่านสาย fiber optic เข้ากล้อง) |
Laparoscopic camera | Camera head | n:lapcam | 5 | cam | Transmit the image from the lens to the monitor, adjust focus and white balance (ส่งภาพจาก lens ขึ้นจอ ปรับ focus และ white balance) | ชิ้นที่ลูกศรชี้
Laparoscope | Telescope ; Lens | n:laplens | 5 | cam | Visualize the abdominal cavity at different angles, e.g. 0° and 30° (มองในช่องท้อง เลือกมุมได้ เช่น 0° และ 30°) | แท่งยาวที่ลูกศรชี้
Laparoscopic instruments | Laparoscopic grasper, scissors, dissector | n:lapinst f:lapinst | 5 | | Grasp, cut, retract and cauterize through trocars (จับ ตัด รั้ง จี้ ผ่าน trocar) | ด้ามยาว
Endostapler | Endo GIA ; Endoscopic stapler | f:endostapler | 5 | stp | Cut and staple simultaneously in laparoscopic surgery (ตัดพร้อมเย็บในการผ่าตัดผ่านกล้อง) |
Nasogastric tube | NG tube | r:ngtube n:ng | 6 |  | Gastric decompression in gut obstruction (ลดแรงดันในกระเพาะเมื่อลำไส้อุดตัน) ; Feeding (ให้อาหาร) ; UGIB evaluation (ประเมินเลือดออกทางเดินอาหารส่วนบน) ; Gastric lavage (ล้างท้อง) | แบบ 1 ช่อง = Levin · 2 ช่อง = Salem sump
Chest tube | Intercostal drain (ICD) ; Thoracostomy tube | r:chest s:icd | 6 | drn | Drain pneumothorax, hemothorax, pleural effusion or empyema (ระบายลม เลือด น้ำ หรือหนองในช่องเยื่อหุ้มปอด) | Closed · รูปแท่งโลหะด้านใน = trocar
Jackson-Pratt drain | JP drain | n:jp s:jp s:jptube | 6 | drn | Drain and monitor for anastomotic leak after abdominal surgery (ระบายและเฝ้ารอยต่อรั่วหลังผ่าตัดช่องท้อง) | Closed, active (มีแรงดูด) · กระเปาะบีบ
Redivac drain | Closed suction drain ; Hemovac drain | n:redi2 n:redi1 s:minivac | 6 | drn | Drainage after MRM or thyroidectomy to prevent seroma and hematoma (ระบายหลังตัดเต้านมหรือไทรอยด์ กันน้ำเหลืองและเลือดคั่ง) | Closed, active (มีแรงดูด) · จุกเขียวยุบ = ยังดูดอยู่ จุกพอง = หมดแรงดูด
Penrose drain | Open drain | n:penrose s:penrose s:penrose2 | 6 | drn | Drain pus, e.g. anorectal abscess, ruptured appendicitis (ระบายหนอง เช่น ฝีรอบทวาร ไส้ติ่งแตก) | Open, passive (ไม่มีแรงดูด) · ท่อยางแบน
One-way urinary catheter | Red rubber catheter ; Nelaton catheter ; Straight catheter | s:redrubber | 6 | fol | Intermittent catheterization (สวนปัสสาวะเป็นครั้งคราวแล้วเอาออก) | ไม่มี balloon
Two-way Foley catheter | 2-way Foley ; Indwelling urinary catheter | r:foley2 n:foley2 | 6 | fol | Acute urinary retention (ปัสสาวะไม่ออกเฉียบพลัน) ; Monitor urine output (ติดตามปริมาณปัสสาวะ) ; Collect urine specimen (เก็บปัสสาวะส่งตรวจ) | 2 ช่อง: ปัสสาวะออก + balloon · 1 Fr = 0.33 mm
Three-way Foley catheter | 3-way Foley ; Irrigation catheter | r:foley3 n:foley3 | 6 | fol | Continuous bladder irrigation for hematuria with clots, e.g. after TURP (สวนล้างกระเพาะปัสสาวะต่อเนื่องเมื่อมีเลือดและลิ่ม เช่น หลัง TURP) | 3 ช่อง: ปัสสาวะออก + balloon + irrigation
Double J stent | DJ stent ; Ureteral stent | n:djj s:djj | 6 |  | Drain urine from kidney to bladder in ureteral obstruction (ระบายปัสสาวะจากไตลงกระเพาะปัสสาวะเมื่อท่อไตอุดตัน) | ปลายม้วนสองข้าง
PICC line | Peripherally inserted central catheter | r:picc n:picc | 6 | | Total parenteral nutrition, TPN (ให้สารอาหารทางหลอดเลือดดำ) ; Chemotherapy (ให้ยาเคมีบำบัด) | ใส่ที่แขน ปลายอยู่ที่ SVC
Proctoscope | Anoscope | r:procto n:procto n:procto2 | 7 | scp | Diagnose hemorrhoid and anal fissure (ดูริดสีดวงและแผลปริที่ทวาร) ; Identify anal fistula tract (หาทางของ fistula) ; Biopsy (ตัดชิ้นเนื้อ) |
Rigid sigmoidoscope | Rigid proctosigmoidoscope | r:sigscope n:sigscope | 7 | scp | Examine the rectum and sigmoid colon (ส่องดู rectum และ sigmoid) ; Detorsion of sigmoid volvulus (คลาย sigmoid ที่บิด) | มีลูกยางเป่าลม
Colonoscope | Flexible colonoscope | n:colono | 7 | scp | Screen for colorectal cancer (คัดกรองมะเร็งลำไส้ใหญ่) ; Biopsy and polypectomy (ตัดชิ้นเนื้อและตัดติ่งเนื้อ) ; Find the source of LGIB (หาสาเหตุเลือดออกทางเดินอาหารส่วนล่าง) |
DuoDERM | Hydrocolloid dressing | n:duoderm | 8 | drs | Superficial wounds with low to moderate exudate, e.g. stage 2 pressure ulcer (แผลตื้น น้ำเหลืองน้อย–ปานกลาง เช่น แผลกดทับ stage 2) |
Tegaderm | Transparent film dressing | n:tegaderm | 8 | drs | Cover dry wounds or IV sites, waterproof and transparent (ปิดแผลแห้งหรือสาย IV กันน้ำ เห็นแผลได้) |
Bactigras | Chlorhexidine tulle gras ; Paraffin gauze dressing | n:bactigras | 8 | drs | Non-adherent antiseptic dressing for abrasion, burn and skin graft (ปิดแผลถลอก แผลไหม้ skin graft ไม่ติดแผล กันเชื้อ) |
Foam dressing | Polyurethane foam dressing | n:foam | 8 | drs | Moderate to heavy exudate (แผลน้ำเหลืองปานกลาง–มาก) ; Pressure relief (รองกันกดทับ) |
Fixomull stretch | Adhesive non-woven fabric | n:fixomull | 8 | tap | Secure dressings over a wide area or joint (ติดยึดผ้าปิดแผลเป็นบริเวณกว้างหรือบนข้อ) |
Ioban | Iodophor-impregnated incise drape | n:ioban | 8 | | Cover the skin before incision to reduce wound contamination (ปิดผิวหนังก่อนลงมีด ลดเชื้อปนเปื้อนแผล) |
Transpore | Transparent porous plastic tape | n:transpore | 8 | tap | Secure gauze or tubing (ติดยึด gauze หรือสาย ฉีกง่าย) |
Conforming bandage | Stretch gauze bandage | n:bandage | 8 | tap | Wrap and hold dressings on limbs or joints (พันยึดผ้าปิดแผลที่แขนขาหรือข้อ) |
Terramycin | Oxytetracycline + polymyxin B ointment | n:terramycin | 8 | | Antibiotic ointment for the eye or wounds near the eye (ขี้ผึ้งปฏิชีวนะ ทาตาหรือแผลใกล้ตา) |
Innotape | Silicone tape | n:innotape | 8 | tap | Gentle fixation on fragile skin (ติดยึดบนผิวบอบบาง ลอกไม่เจ็บ) |
Ostomy bag | Colostomy bag ; Colostomy pouch | r:ostbag n:bag1 n:bag2 s:ostbag | 9 | ost | Collect stool from a stoma, e.g. after APR or Hartmann's procedure (รองรับอุจจาระจาก stoma เช่น หลัง APR หรือ Hartmann) | 1 ชิ้น = แป้นติดถุง · 2 ชิ้น = แยกกัน
Ostomy baseplate | Ostomy wafer ; Flange | r:ostbase s:ostbase | 9 | ost | Attach the bag and protect peristomal skin (แป้นยึดถุงและกันผิวรอบ stoma เปื่อย) | 
Skin barrier powder | Stoma powder | n:powder n:powder2 | 9 | ost | Absorb moisture on weepy peristomal skin (โรยรอบ stoma ดูดความชื้นที่ผิวแฉะ) |
Skin barrier paste | Stoma paste | n:paste n:paste2 | 9 | ost | Fill gaps around the stoma to level the skin and prevent leakage (อุดร่องรอบ stoma ให้ผิวเรียบ กันรั่ว) |
Skin barrier film | No-sting barrier film ; Cavilon | n:film | 9 | ost | Protect peristomal skin from stool and adhesive (เคลือบผิวรอบ stoma กันระคายจากอุจจาระและกาว) |
Fine long non-toothed forceps | Long smooth forceps | s:finenon | 1 | fcp | Grasp small, deep, delicate tissue (จับของเล็ก อยู่ลึก และบอบบาง) | ยาว ปลายเล็ก ไม่มีเขี้ยว
Scalpel handle No. 3 | Bard-Parker handle ; Knife handle | s:handle3 | 2 |  | Hold blade No. 10, 11, 12 and 15 (ใส่ใบมีดเบอร์ 10, 11, 12, 15) | ใบมีดชุดเดียวกันใส่กับด้าม No. 7 ได้
Alexis retractor | Wound protector ; Alexis wound retractor | | 3 | | Protect and retract the wound edge, e.g. open appendectomy (กันขอบแผลปนเปื้อนและถ่างแผล เช่น ผ่าไส้ติ่งแบบเปิด) | ? ห่วงยางสองวงเชื่อมด้วยแผ่นพลาสติกใส
EGD scope | Esophagogastroduodenoscope ; Gastroscope | | 7 | | Examine esophagus, stomach and duodenum with biopsy, e.g. esophageal cancer (ส่องหลอดอาหาร กระเพาะ duodenum และตัดชิ้นเนื้อ เช่น มะเร็งหลอดอาหาร) | ? กล้องอ่อน ใส่ทางปาก
Fundoscope | Ophthalmoscope | | 7 | | Look for papilledema in increased ICP (ดูจานประสาทตาบวมเมื่อความดันในกะโหลกสูง) | ? เครื่องมือส่องตาผ่านรูม่านตา
Needle No. 18 or 21 | Drawing-up needle | | 10 | inj | Draw up local anesthetic (ดูดยาชาเข้า syringe) | ? เข็มใหญ่ หัวสีชมพูหรือสีเขียว ใช้ก่อนเปลี่ยนเป็นเข็มเล็ก
Needle No. 24 | Injection needle | | 10 | inj | Inject local anesthetic around the wound (ฉีดยาชารอบแผล) | ? เข็มเล็ก หัวสีม่วง
Fogarty catheter | Embolectomy catheter | s:fogarty | 6 | vas | Remove arterial embolus in acute limb ischemia (ดึงลิ่มเลือดออกจากหลอดเลือดแดงเมื่อขาขาดเลือดเฉียบพลัน) | ปลายมีลูกโป่งเล็ก
Angioplasty balloon catheter | Balloon catheter ; PTA balloon | | 10 | vas | Dilate a narrowed artery (ขยายหลอดเลือดแดงที่ตีบ) | ? สายสวนมีลูกโป่งทรงยาว ใช้ร่วมกับ angiography
Vacuum dressing | Negative pressure wound therapy (NPWT) ; VAC dressing | | 10 | drs | Large open wound after debridement, e.g. necrotizing fasciitis (แผลเปิดใหญ่หลังตัดเนื้อตาย เช่น necrotizing fasciitis) | ? แผ่น foam ปิดด้วยฟิล์มใส ต่อเครื่องดูดความดันลบ
Moist dressing | Wet dressing | | 10 | drs | Burn wound, barrier against infection and exudate absorption (แผลไหม้ กันเชื้อและซับน้ำเหลือง) | ? ผ้า sterile ชุบน้ำหรือ saline อุณหภูมิห้อง
Vaseline gauze | Petrolatum gauze | | 10 | drs | Cover omphalocele to prevent heat and fluid loss (คลุม omphalocele กันเสียความร้อนและน้ำ) | ? ผ้า gauze เคลือบไขมัน
Bowel bag | Sterile intestinal bag | | 10 | | Cover exposed bowel in gastroschisis (คลุมลำไส้ที่ออกมานอกท้องใน gastroschisis) | ? ถุงพลาสติก sterile ใส่ตัวทารกครึ่งล่าง
Orogastric tube | OG tube | | 10 | | Gastric decompression in newborns, e.g. gastroschisis (ลดแรงดันในกระเพาะของทารก เช่น gastroschisis) | ? สายที่ใส่ทางปากลงกระเพาะ
Elastic bandage | Compression bandage | | 10 | | Compression for lymphedema (พันกระชับลดแขนขาบวมจาก lymphedema) | ? ผ้ายืดพันจากปลายขึ้นโคน
Rubber band ligator | Barron ligator ; Hemorrhoid ligator | | 10 | hem | Ligate internal hemorrhoid grade II–III through a proctoscope (รัดยางริดสีดวงภายใน grade II–III ผ่าน proctoscope) | ? อุปกรณ์ปล่อยห่วงยางขนาดเล็ก
PPH stapler | Circular stapler ; Stapled hemorrhoidopexy | | 10 | hem | Circumferential prolapsed internal hemorrhoid (ริดสีดวงภายในที่ยื่นออกมารอบวง) | ? เครื่องเย็บลวดทรงกลม ใช้ทางทวารหนัก
Core biopsy needle | Tru-cut needle | | 10 | | Tissue diagnosis of a breast mass (ตัดชิ้นเนื้อจากก้อนเต้านม) | ? เข็มใหญ่ที่ได้ชิ้นเนื้อเป็นแท่ง ต่างจาก FNA
Plate and screw | Miniplate | | 10 | | Rigid fixation in ORIF of facial fracture (ยึดกระดูกใบหน้าที่หักหลังจัดเข้าที่) | ? แผ่นโลหะยึดกับกระดูก
DeBakey vascular clamp | Vascular clamp | s:debakeyclamp | 0 | vcl | Occlude a vessel without crushing, e.g. before anastomosis (หนีบหยุดเลือดชั่วคราวโดยไม่ช้ำ เช่น ก่อนต่อหลอดเลือด) | ปากยาวงอ ร่องละเอียด = atraumatic
Doyen intestinal clamp | Intestinal clamp ; Non-crushing bowel clamp | s:doyenclamp | 0 | bwl | Occlude bowel without crushing during anastomosis (หนีบลำไส้ส่วนที่เก็บไว้ต่อ กันเนื้อในไหล) | ปากยาวบาง ซี่ห่าง · มีแบบตรงและโค้ง
Payr pylorus clamp | Crushing stomach clamp | s:payr | 0 | bwl | Crush and clamp stomach or bowel to be resected, e.g. gastrectomy (หนีบกระเพาะหรือลำไส้ส่วนที่จะตัดทิ้ง) | หนัก มีข้อต่อหลายจุด = crushing
Long non-toothed forceps | Long plain tissue forceps | s:longnon | 1 | fcp | Grasp delicate tissue deep in the wound (จับเนื้อบอบบางที่อยู่ลึก) | ยาว ปลายทู่ ไม่มีเขี้ยว
Fine long toothed forceps | Fine long tooth tissue forceps | s:finetooth | 1 | fcp | Grasp small, tough tissue deep in the wound (จับเนื้อเหนียวชิ้นเล็กที่อยู่ลึก) | ยาว ปลายเล็ก มีเขี้ยว
Castroviejo needle holder | Castro-Viejo needle holder | s:castro | 4 | | Hold a fine needle in microsurgery, vascular or eye surgery (จับเข็มเล็กมากในงานผ่าตัดละเอียด เช่น หลอดเลือดเล็ก ตา) | ด้ามสปริง ไม่มีห่วงนิ้ว จับแบบปากกา
Langenbeck retractor | Langenbeck | s:langenbeck | 3 | ret | Retract skin and muscle in small to medium wounds, e.g. hernia, thyroid (รั้งผิวหนังและกล้ามเนื้อในแผลเล็ก–กลาง เช่น ไส้เลื่อน ไทรอยด์) | ใบเล็กงอฉาก ด้ามยาวเป็นห่วง
Doyen retractor | Doyen abdominal retractor | s:doyenret | 3 | ret | Retract the abdominal wall and bladder in pelvic surgery, e.g. cesarean section (รั้งผนังหน้าท้องและกระเพาะปัสสาวะในผ่าตัดอุ้งเชิงกราน เช่น ผ่าคลอด) | ใบกว้างโค้งเหมือนอาน
Weitlaner retractor | Weitlaner self-retaining retractor | s:weitlaner s:weitlaner2 | 3 | ret | Self-retaining exposure of superficial wounds, e.g. hernia, limb (ถ่างแผลตื้นค้างไว้ เช่น ไส้เลื่อน แขนขา) | ปลายเป็นซี่คราดหลายซี่ มีตัวล็อก
Gelpi retractor | Gelpi self-retaining retractor | s:gelpi s:gelpi2 | 3 | ret | Self-retaining exposure of deep, narrow wounds, e.g. perineum (ถ่างแผลลึกแคบค้างไว้ เช่น ฝีเย็บ) | ปลายแหลมข้างละ 1 ซี่ มีตัวล็อก
St. Mark perineal retractor | St. Mark's retractor | s:stmark | 3 | ret | Self-retaining perineal exposure, e.g. APR (ถ่างแผลฝีเย็บและรอบทวารค้างไว้ เช่น APR) | ใบกว้างหลายซี่สองข้าง มีตัวล็อก
Scalpel handle No. 4 | Knife handle | s:handle4 | 2 | | Hold large blades, e.g. No. 22 and 23 (ใส่ใบมีดใหญ่ เช่น เบอร์ 22, 23) | ใหญ่กว่าด้าม No. 3
Blade No. 12 | #12 blade ; Hook blade | s:blade12 | 2 | bld | Cut from inside outward, e.g. suture removal (เกี่ยวตัดจากในออกนอก เช่น ตัดไหม) | งอเป็นตะขอ คมด้านใน · ใส่ด้าม No. 3
Blade No. 22 | #22 blade | s:blade22 | 2 | bld | Large incision through thick skin (กรีดแผลใหญ่ผ่านผิวหนังหนา) | เหมือน No. 10 แต่ใหญ่กว่า · ใส่ด้าม No. 4
Blade No. 23 | #23 blade | s:blade23 | 2 | bld | Abdominal skin incision (กรีดเปิดหน้าท้อง) | ใบใหญ่ ปลายโค้งเฉียง · ใส่ด้าม No. 4
Frazier suction tip | Ferguson suction tip | s:frazier | 4 | suc | Suction in a narrow or delicate field, e.g. neurosurgery, ENT (ดูดในที่แคบหรืองานละเอียด เช่น สมอง หูคอจมูก) | ท่อเล็กงอ มีรูที่ด้ามไว้คุมแรงดูด
T-tube | Kehr's T-tube | s:ttube | 6 | drn | Temporary drainage of the common bile duct after surgery (ระบายน้ำดีจาก CBD ชั่วคราวหลังผ่าตัด) | Closed, passive · รูปตัว T
Levin tube | Single-lumen NG tube | s:levin | 6 | ng | Feeding (ให้อาหาร) ; Intermittent gastric suction (ดูดน้ำในกระเพาะเป็นครั้งคราว) | 1 ช่อง ไม่มี air vent
Salem sump tube | Sump tube ; Double-lumen NG tube | s:salem | 6 | ng | Continuous gastric suction for decompression (ดูดระบายกระเพาะแบบต่อเนื่อง) | 2 ช่อง: suction + air vent กันสายดูดติดผนังกระเพาะ
Moss tube | Moss gastrostomy tube | s:moss | 6 | ng | Gastric decompression with simultaneous feeding (ดูดระบายกระเพาะพร้อมให้อาหารได้ในสายเดียว) | 3 ช่อง: gastric balloon + feeding + aspiration
Sengstaken-Blakemore tube | SB tube ; Blakemore tube | s:blakemore | 6 | ng | Balloon tamponade for bleeding esophageal varices (กดห้ามเลือดหลอดเลือดขอดที่หลอดอาหาร) | 3 ช่อง: esophageal balloon + gastric balloon + gastric aspiration
Minnesota tube | Four-lumen esophagogastric tube | s:minnesota | 6 | ng | Balloon tamponade for bleeding esophageal varices with esophageal suction (กดห้ามเลือดหลอดเลือดขอดที่หลอดอาหาร และดูดเหนือลูกโป่งได้) | 4 ช่อง: เหมือน SB tube + esophageal aspiration
Fluted drain | Blake-type channel drain | s:fluted | 6 | drn | Drain fluid from a surgical bed (ระบายน้ำจากบริเวณผ่าตัด) | ท่อซิลิโคนใส มีร่องยาวตามสาย
Corrugated rubber drain | Corrugated drain | | 6 | drn | Drain pus or fluid from a superficial wound (ระบายหนองหรือน้ำจากแผลตื้น) | ? แผ่นยางลูกฟูก วางในแผลให้ไหลออกมาที่ผ้า gauze (open, passive)
Sump drain | Double-lumen sump drain | | 6 | drn | Continuous suction of large output, e.g. intestinal fistula (ดูดระบายของเหลวปริมาณมากต่อเนื่อง เช่น ลำไส้รั่วออกผิวหนัง) | ? สายระบายแบบเปิดที่มีแรงดูด และมีช่องให้อากาศเข้า (open, active)
Malecot catheter | Four-winged catheter ; Mushroom catheter | s:malecot | 6 | fol | Suprapubic cystostomy (ระบายปัสสาวะทางหน้าท้อง) | ปลายมีปีก 4 แฉกกันหลุด ไม่มี balloon
Aortic stent graft | Endovascular stent graft ; EVAR graft | s:stentgraft | 6 | | Endovascular aneurysm repair, EVAR (ซ่อมหลอดเลือดแดงใหญ่โป่งพองผ่านสายสวน) | ท่อผ้าหุ้มโครงลวด แยกเป็นสองขา
'''
S='''
Ethilon | Dafilon | Polyamide (nylon) | synthetic | monofilament | non-absorbable | n:nylon r:nylon | Skin closure (เย็บผิวหนัง) ; Secure Redivac drain (ตรึงสาย Redivac) ; Hernia mesh darning (เย็บสานซ่อมไส้เลื่อน)
Prolene | | Polypropylene | synthetic | monofilament | non-absorbable | n:prolene r:prolene | Vascular anastomosis (ต่อหลอดเลือด) ; Hernia mesh fixation (เย็บตรึง mesh ไส้เลื่อน)
PDS | PDS II ; PDS Plus | Polydioxanone | synthetic | monofilament | absorbable | n:pds r:pds | Abdominal sheath (fascia) closure (เย็บปิด sheath หน้าท้อง) ; Bowel anastomosis (ต่อลำไส้)
Vicryl | Coated Vicryl ; Vicryl Plus | Polyglactin 910 | synthetic | multifilament | absorbable | n:vicryl r:vicryl | Subcutaneous tissue, muscle and sheath closure (เย็บชั้นใต้ผิวหนัง กล้ามเนื้อ และ sheath) ; Bowel anastomosis (ต่อลำไส้)
Silk | Perma-Hand ; Thysilk | Silk | natural | multifilament | non-absorbable | n:silk r:silk | Ligate vessels to be divided (ผูกหลอดเลือดที่จะตัดทิ้ง) ; Secure chest drain (ตรึงสายระบายทรวงอก) ; Mark specimen (ทำเครื่องหมายชิ้นเนื้อ)
Chromic catgut | Progut ; Chromic gut | Chromic catgut | natural | multifilament | absorbable | n:catgut r:catgut | Perineal repair (เย็บฝีเย็บ) ; Peritoneal closure (เย็บปิด peritoneum) ; Hemorrhoidal tissue (เย็บเนื้อริดสีดวง)
Plain catgut | Plain gut | Plain catgut | natural | multifilament | absorbable | n:plaingut | Mucosa or fast-healing tissue (เย็บเยื่อบุหรือเนื้อที่หายเร็ว)
Monocryl | | Poliglecaprone 25 | synthetic | monofilament | absorbable | | Subcuticular skin closure (เย็บผิวหนังแบบซ่อนไหม)
Maxon | | Polyglyconate | synthetic | monofilament | absorbable | | Fascial closure (เย็บปิด fascia)
Polysorb | | Lactomer (glycolide + lactide) | synthetic | multifilament | absorbable | | Internal anastomosis (ต่ออวัยวะภายใน) ; Subcutaneous closure (เย็บชั้นใต้ผิวหนัง)
Surgipro | | Polypropylene | synthetic | monofilament | non-absorbable | | Vascular anastomosis (ต่อหลอดเลือด) ; Skin closure (เย็บผิวหนัง)
Monosof | | Polyamide (nylon) | synthetic | monofilament | non-absorbable | | Skin closure (เย็บผิวหนัง)
'''
# ใช้อื่น ๆ ที่ไฟล์พูดถึง (โชว์บรรทัด Also ตัวเล็ก ไม่เอาไปถามใน quiz)
X='''
Mosquito clamp|Hold fine suture or dressing, straight type (แบบตรงจับไหมหรือผ้าปิดแผล)
Crile hemostat|Hold suture or dressing, straight type (แบบตรงจับไหมหรือผ้าปิดแผล) ; Double-clamp a vessel, open a fascial plane, pass a suture (หนีบคู่ก่อนตัดหลอดเลือด เปิดชั้น fascia ส่งไหมไปผูก)
Arterial clamp|Hold large tissue (จับเนื้อชิ้นใหญ่) ; Double-clamp a vessel, open a fascial plane, pass a suture (หนีบคู่ก่อนตัดหลอดเลือด เปิดชั้น fascia ส่งไหมไปผูก)
Right angle clamp|Dissect through a small wound (เลาะผ่านแผลเล็ก) ; Double-clamp a vessel, open a fascial plane, pass a suture (หนีบคู่ก่อนตัดหลอดเลือด เปิดชั้น fascia ส่งไหมไปผูก)
Towel clamp|Hold dermis (จับชั้น dermis) ; Fix suction tube and cautery wire, hold ribs in flail chest (ยึดสายดูดและสายจี้ จับซี่โครงใน flail chest)
Allis tissue forceps|Skin flap, fibrous tissue, aponeurosis, bone (ชั้นผิวหนังที่เลาะ เนื้อพังผืด aponeurosis กระดูก)
Babcock clamp|Gallbladder, ureter, bladder, lymph node, vas deferens, fimbriae, taenia coli (ถุงน้ำดี ท่อไต กระเพาะปัสสาวะ ต่อมน้ำเหลือง ท่อนำอสุจิ ปลายท่อนำไข่ taenia coli)
Kocher clamp|Joint capsule, tendon, ligament, bone, thyroid, vessels, bowel before division (เยื่อหุ้มข้อ เอ็น กระดูก ไทรอยด์ หลอดเลือด และลำไส้ก่อนตัด)
Sponge holder|Hold gallbladder, cervix or stomach, help draping (จับถุงน้ำดี ปากมดลูก กระเพาะ และช่วยปูผ้า)
Tooth forceps|Hold aponeurosis, or the needle while suturing, test numbness (จับ aponeurosis หรือเข็มตอนเย็บ จิ้มทดสอบว่าชา)
Non-tooth forceps|Viscera, peritoneum, nerve, vessels, dead tissue (อวัยวะภายใน เยื่อบุช่องท้อง เส้นประสาท หลอดเลือด เนื้อตาย)
Mayo scissors (curved)|Sheath, aponeurosis, deeper tissue (sheath, aponeurosis และเนื้อที่ลึกลงไป)
Metzenbaum scissors|Lipoma, heart (ก้อนไขมัน หัวใจ)
Blade No. 11|Puncture (เจาะ)
Army-Navy retractor|Expose the skin layer (เปิดชั้นผิวหนัง)
Richardson retractor|Breast, chest surgery, hepatectomy (ผ่าตัดเต้านม ช่องอก และตับ)
Deaver retractor|Retract bowel (รั้งลำไส้)
Malleable retractor|Shield under the wound while suturing bowel (รองใต้แผลตอนเย็บลำไส้)
Linear stapler|Ligation and anastomosis (เย็บปิดและช่วยต่อลำไส้)
Hemoclip|Intraoperative hemostasis (ห้ามเลือดระหว่างผ่าตัด)
Electrocautery|Seal appendiceal stump mucosa, anal wart excision (จี้เยื่อบุตอไส้ติ่ง ตัดจี้หูดทวารหนัก)
Yankauer suction tube|Some intra-abdominal suction (ดูดในช่องท้องได้บ้าง)
Prolene mesh|Not for herniorrhaphy (ไม่ใช้ใน herniorrhaphy)
Nasogastric tube|Gastric sampling, medication, contrast study, post-operative, CXR landmark (เก็บน้ำในกระเพาะส่งตรวจ ให้ยา ใส่สารทึบรังสี หลังผ่าตัด ระบุตำแหน่งใน CXR)
Chest tube|Tension pneumothorax, chylothorax (ลมรั่วแบบกดเบียด น้ำเหลืองในช่องเยื่อหุ้มปอด)
Redivac drain|Amputation (หลังตัดแขนขา) ; Dead space around a vascular anastomosis (ช่องว่างรอบรอยต่อหลอดเลือด)
Penrose drain|Dense collection (สิ่งคั่งข้น) ; Superficial wound with fluid (แผลตื้นที่มีน้ำออก)
Two-way Foley catheter|Pelvic or prolonged surgery, neurogenic bladder, bedridden, bladder irrigation (ผ่าตัดอุ้งเชิงกรานหรือผ่านาน neurogenic bladder ผู้ป่วยติดเตียง สวนล้าง)
Double J stent|Kidney stone, urinary diversion (นิ่วในไต เบี่ยงทางเดินปัสสาวะ)
PICC line|CVP monitoring, venous sampling (วัด CVP เจาะเลือด)
Proctoscope|Rubber band ligation, anal wart (รัดยางริดสีดวง ดูหูดทวารหนัก)
Colonoscope|Follow-up of colon cancer (ติดตามมะเร็งลำไส้ใหญ่)
Ostomy bag|LAR with colostomy (หลัง LAR ที่มี colostomy)
Ethilon|Tendon repair (เย็บเอ็น)
Prolene|Sheath and skin closure, vessel ligation (เย็บ sheath ผิวหนัง และผูกหลอดเลือด)
PDS|Hollow viscus organ (เย็บอวัยวะกลวง)
Vicryl|Breast, fat, aponeurosis, hernia (เต้านม ไขมัน aponeurosis ไส้เลื่อน) ; Not for tendon (ห้ามใช้เย็บเอ็น)
Silk|Secure Penrose drain, double ligation of the appendiceal stump, skin (ตรึง Penrose ผูกตอไส้ติ่งสองรอบ เย็บผิวหนัง)
Chromic catgut|Bowel anastomosis, appendectomy, liver and spleen repair (ต่อลำไส้ ผ่าไส้ติ่ง เย็บตับและม้าม)
Surgipro|Reapproximate laceration (เย็บขอบแผลฉีกขาด)
Monosof|Reapproximate laceration (เย็บขอบแผลฉีกขาด)
Rochester hemostat|Double-clamp a vessel, open a fascial plane, pass a suture (หนีบคู่ก่อนตัดหลอดเลือด เปิดชั้น fascia ส่งไหมไปผูก)
Tonsil clamp|Double-clamp a vessel, open a fascial plane, pass a suture (หนีบคู่ก่อนตัดหลอดเลือด เปิดชั้น fascia ส่งไหมไปผูก)
Mayo scissors (straight)|Tissue near the wound surface (ตัดเนื้อใกล้ผิวแผล)
Jackson-Pratt drain|Large post-operative output, abscess, fluid after injury (น้ำออกมากหลังผ่าตัด ฝี น้ำคั่งหลังบาดเจ็บ)
Three-way Foley catheter|Prevent clot retention while finding the bleeding source (กันลิ่มเลือดอุดระหว่างหาสาเหตุ)
Trocar|Insert the camera (ใส่กล้อง)
'''
P=dict(r='r04_q',f='fsi_',n='fs2_',s='fs3_')
sp=lambda x:[y.strip() for y in x.split(';') if y.strip()]
def img(t):
    o=[P[x[0]]+x[2:] for x in t.split()]
    for k in o:assert os.path.exists(f'img/{k}.jpg'),k
    return o
ic=[];sc=[]
# สีด้าย | สีซอง (ผู้ใช้สั่ง 28 ธ.ค. 2026 08:05) — อ่านจากรูปซองในไฟล์ + ฉลาก Ethicon/Medtronic · Covidien 4 ตัวไฟล์ไม่มีรูปซอง หาแหล่งยืนยันสีซองไม่ได้ → บอกตรง ๆ ห้ามเดา · #hex = จุดสีบนการ์ด
COL={'Ethilon':('Black (ดำ) · Dafilon: blue (น้ำเงิน)','#1b1b1f #1f4fa3','Green (เขียว)','#5fbf7f'),
'Prolene':('Blue (น้ำเงิน)','#1f6fd0','Blue (ฟ้า)','#58a9e0'),
'PDS':('Violet (ม่วง)','#5a3fb5','Silver-gray (เทาเงิน)','#9aa0a8'),
'Vicryl':('Violet (ม่วง) · มีแบบไม่ย้อม (ขาว)','#7a4fc0 #f4f1ea','Violet (ม่วง)','#a78bd8'),
'Silk':('Black (ดำ)','#1b1b1f','Light blue (ฟ้าอ่อน)','#63b7e6'),
'Chromic catgut':('Brown (น้ำตาล) เปียกน้ำยา','#7c5a36','Brown / mustard (น้ำตาล หรือเหลืองมัสตาร์ด)','#b98d4a #e3a93a'),
'Plain catgut':('Yellowish-tan (เหลืองอ่อนอมน้ำตาล)','#d9c08a','Yellow (เหลือง)','#f2dc1e'),
'Monocryl':('Undyed (ใส) หรือ violet (ม่วง)','#f4f1ea #7a4fc0','Coral (ส้มอมชมพู)','#f0846a'),
'Maxon':('Green (เขียว) หรือ undyed (ใส)','#2f9d6a #f4f1ea','',''),
'Polysorb':('Violet (ม่วง) หรือ undyed (ขาว)','#7a4fc0 #f4f1ea','',''),
'Surgipro':('Blue (น้ำเงิน)','#1f6fd0','',''),
'Monosof':('Black (ดำ) หรือ undyed (ใส)','#1b1b1f #f4f1ea','','')}
for l in I.strip().split('\n'):
    a=[x.strip() for x in l.split('|')];assert len(a)==7,l
    c=dict(n=a[0],al=sp(a[1]),k=img(a[2]),g=int(a[3]),u=sp(a[5]))
    if a[4]:c['fam']=a[4]
    if a[6].startswith('?'):c['q']=a[6][1:].strip()
    elif a[6]:c['t']=a[6]
    assert c['k'] or c.get('q'),l;ic.append(c)
for l in S.strip().split('\n'):
    a=[x.strip() for x in l.split('|')];assert len(a)==8,l
    c=dict(n=a[0],al=sp(a[1]),k=img(a[6]),g=0 if a[6] else 1,u=sp(a[7]),md=a[2],rows=[['Trade',' · '.join([a[0]]+sp(a[1]))],['Generic',a[2]],['ที่มา',a[3]],['Filament',a[4]],['Absorb',a[5]]],ch=' · '.join(a[3:6]))
    a1,h1,a2,h2=COL.pop(a[0]);c['rows']+=[['สีด้าย',a1,h1.split()],['สีซอง',a2 or 'ไฟล์ไม่มีรูปซอง ยังยืนยันสีไม่ได้',h2.split()]]
    if not c['k']:c['q']=a[0]
    sc.append(c)
assert not COL,COL
sc.append(dict(n='Retention suture',al=['Tension suture'],k=img('n:retention'),g=2,u=['Prevent abdominal wound dehiscence (กันแผลหน้าท้องแยก)'],md='Retention suture',rows=[['วัสดุ','ไหม non-absorbable เบอร์ 1 ร้อยท่อรอง'],['เทคนิค','เย็บทะลุทุกชั้น ห่างกัน 10 cm ผูกหลวม ๆ']]))
assert len({c['n'] for c in ic})==len(ic)
for c in ic+sc:
    for u in c['u']:assert re.fullmatch(r'[^ก-๙]+ \([^()]*[ก-๙][^()]*\)',u),(c['n'],u)   # การใช้ = อังกฤษหลัก (ไทย) — ผู้ใช้สั่ง 27 ธ.ค. 2026 19:48
AM=dict(ng=['Nasogastric tube','Levin tube','Salem sump tube','Orogastric tube'],tf=['Tooth forceps','Non-tooth forceps','Long non-toothed forceps','Fine long toothed forceps','Fine long non-toothed forceps'],bl=['Blade No. 10','Blade No. 22'],ur=['Two-way Foley catheter','Fogarty catheter'],fo=['Jackson-Pratt drain','Fluted drain'])   # รูปแยกกันไม่ขาด → ไม่เป็นช้อยหลอกกันทุกแบบคำถาม
for k,v in AM.items():
    for n in v:next(c for c in ic if c['n']==n)['am']=k
XX=dict(l.split('|',1) for l in X.strip().split('\n'))
for c in ic+sc:
    if c['n'] in XX:c['x']=sp(XX.pop(c['n']));assert all(re.fullmatch(r'[^ก-๙]+ \([^()]*[ก-๙][^()]*\)',u) for u in c['x']),c
assert not XX,XX
D=[dict(id='ssinst2',title='Instruments: ชื่อ + ใช้ทำอะไร',inst='mdcu',wards=['subspe'],h1=['Instruments','ชื่อ + ใช้ทำอะไร'],sub=f'เครื่องมือและอุปกรณ์ {len(ic)} ชิ้น · รวมจาก 4 ไฟล์ (สรุป Surgical instrument · R04 OSCE + MEQ (2) · R03 Surgical Tools, Suture · R03 Surgical instruments)',
 ask='ชื่ออะไร (ทุกชื่อ) และใช้ทำอะไร?',front='รูป',back='ชื่อ + ใช้',mlabel='จับคู่รูปกับชื่อ',qz=[dict(f='n',ask='ชิ้นนี้ชื่ออะไร?'),dict(f='u',ask='ชิ้นนี้ใช้ทำอะไร?')],qask='',groups=[dict(name=g,short=g) for g in G],cards=ic),
 dict(id='sssuture',title='Suture materials',inst='mdcu',wards=['subspe'],h1=['Suture','คุณสมบัติ + ใช้ทำอะไร'],sub=f'ไหมเย็บ {len(sc)-1} ชนิด + Retention suture · Trade, generic, natural/synthetic, filament, absorb, สีด้าย, สีซอง, ใช้ทำอะไร',
 ask='Trade · Generic · Natural/Synthetic · Filament · Absorb · สีด้าย · สีซอง · ใช้ทำอะไร?',front='ไหม',back='เฉลย',mlabel='จับคู่ไหมกับชื่อ generic',qz=[dict(f='c',ask='คุณสมบัติของไหมนี้คือข้อใด?'),dict(f='m',ask='ชื่อ generic คือข้อใด?')],qask='',groups=[dict(name=g,short=g) for g in('มีรูปในไฟล์','ชื่อการค้าอื่นในไฟล์','เทคนิค')],cards=sc)]
p='site/flash_data.js';s=open(p,encoding='utf-8').read();M='/* >>> parts/flash/subspe_tools.py */'
s=s.split(M)[0].rstrip('\n')+'\n'+M+'\nFLASH.push('+',\n'.join(json.dumps(d,ensure_ascii=False) for d in D)+');\n'
open(p,'w',encoding='utf-8').write(s);print(len(ic),'instruments',len(sc),'sutures','·'.join(f'{g}:{sum(c["g"]==i for c in ic)}' for i,g in enumerate(G)))
