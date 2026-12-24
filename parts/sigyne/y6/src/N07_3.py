import sys;sys.path.insert(0,'parts/sigyne/y6');from mk6 import *
S('SI127|Ro401–402|22','SI132|Ro406|2',
interp="<b>มีพยาธิยืนยันมะเร็งปากมดลูกแล้ว</b> — ถามการตรวจที่ไม่อยู่ในรายการ classic FIGO clinical staging ต้องแยกเครื่องมือที่ใช้<b>หาระยะ</b>ออกจากเครื่องมือที่ใช้หารอยโรคก่อนมะเร็ง",
why="Classic FIGO staging ออกแบบให้ทำได้ทุกประเทศ จึงใช้<b>การตรวจร่างกายและเครื่องมือพื้นฐาน</b>: pelvic/rectovaginal exam (ทำใต้ยาสลบได้) cystoscopy, proctoscopy, IVP และ chest X-ray เพื่อตอบว่าลามถึง parametrium ผนังเชิงกราน bladder, rectum หรือปอดหรือยัง ส่วน <b>colposcopy</b> ขยายดูผิวปากมดลูกเพื่อหาจุดตัดชิ้นเนื้อ ไม่ได้บอกการลุกลามออกนอกปากมดลูก ตั้งแต่ <b>FIGO 2018</b> ใช้ภาพรังสีและพยาธิร่วมจัดระยะได้",
tail="ไฟล์เฉลย C ระบุว่า colposcopy เป็น <b>\"diagnostic tool for preinvasive disease\"</b>",
wrong=dict(
D="ข้อความถูก: proctoscopy อยู่ในรายการ classic FIGO ใช้ดูว่าลาม <b>rectal mucosa (IVA)</b> หรือไม่ ปัจจุบันเลือกทำเมื่อ<b>ถ่ายเป็นเลือด ปวดเบ่ง</b> หรือภาพรังสีสงสัย ไม่ต้องทำทุกราย",
E="ข้อความถูก: pelvic และ rectovaginal exam เป็น<b>แกนของ clinical staging</b> การคลำผ่าน rectum บอกว่า parametrium หนาถึงผนังเชิงกรานหรือไม่ จึงแยก <b>IIB กับ IIIB</b> ได้"),
trap="ทั้ง colposcopy, cystoscopy และ proctoscopy ลงท้ายคล้ายกันจนคิดว่าเป็นกลุ่มเดียวกัน — ให้ถามว่า<b>ตรวจอวัยวะใด</b>: bladder กับ rectum คือทางลามของ stage IVA ส่วน colposcopy ดูแค่<b>ผิวปากมดลูกที่รู้อยู่แล้วว่าเป็นมะเร็ง</b>",
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ไฟล์เตือนว่า FIGO 2018 ทำ cystoscopy/proctoscopy <b>เฉพาะเมื่อสงสัยการลุกลาม</b> และใช้ MRI, CT, PET ได้ แต่คำว่า \"classic\" ทำให้คำตอบยังเป็น colposcopy")

m='SI127|Ro407–408|11'
F(m,
interp="<b>HPV บวก</b> แต่ Pap ลบโดยเก็บ transformation zone ได้ไม่พอ → ผลลบนี้เชื่อถือได้น้อย ถามขั้นต่อไปเมื่อ<b>ไม่รู้ genotype</b> และ cytology ช่วยลดความเสี่ยงให้ไม่ได้",
why="มะเร็งปากมดลูกเกิดที่ <b>transformation zone</b> ถ้าไม่ได้เซลล์จากบริเวณนี้ ผล negative อาจแค่<b>เก็บไม่โดนรอยโรค</b> เมื่อ HPV บวกอยู่จึงยังตัด CIN 2–3 ไม่ได้ การส่องกล้องช่วยดูบริเวณนั้นโดยตรงและตัดชิ้นเนื้อได้ทันที แนวทางแยกเป็นสองกรณี: ตัวอย่าง <b>unsatisfactory</b> + HPV บวก ส่องกล้องได้ ส่วน NILM ที่ขาดเพียง TZ component จัดการแบบ NILM คือดู genotype หรือ co-test 1 ปี",
tail="ไฟล์เฉลย B โดยอธิบายว่า <b>\"The seniors keyed colposcopy\"</b>",
wrong=dict(
A="LBC ซ้ำ 1 ปีดูแต่เซลล์ จึง<b>ทิ้งข้อมูล HPV บวก</b> ซึ่งเป็นตัวบอกความเสี่ยงหลัก — จะถูกถ้าเป็นหญิง 23 ปี ผลคัดกรองเป็น <b>LSIL ครั้งแรก</b> ซึ่ง ASCCP ให้ตรวจ cytology ซ้ำใน 1 ปี",
C="Conization เพื่อรักษาทำก่อนมีพยาธิเป็น<b>การรักษาเกินจำเป็น</b> และเสี่ยงคลอดก่อนกำหนด — จะถูกถ้าเป็นหญิง 39 ปี <b>ชิ้นเนื้อยืนยัน CIN 3</b> เห็นรอยโรคไม่ครบใน canal และ HPV 16 บวก",
D="Conventional Pap มีข้อจำกัดเดิมคือ<b>ไวต่ำและอาจไม่ได้ TZ อีก</b> และรอนานโดยไม่ตรวจ HPV — จะถูกถ้าเป็นหญิง 24 ปี ติดเชื้อ HIV <b>cytology ปีนี้ปกติ</b> ซึ่ง RTCOG ให้ตรวจทุก 1 ปี",
E="Co-test 1 ปีเป็นแผนของ <b>NILM ที่เชื่อถือได้</b>และ HPV ไม่ใช่ 16/18 จึงใกล้เคียงที่สุด — จะถูกถ้าเป็นหญิง 35 ปี cytology <b>satisfactory เป็น NILM</b> และตรวจ genotype แล้วไม่ใช่ 16/18"),
trap="จำกฎ <b>\"HPV บวก + Pap ลบ → co-test 1 ปี\"</b> แล้วตอบ E ทันที — กฎนี้ตั้งอยู่บน cytology ที่<b>เชื่อถือได้</b>และรู้ว่าไม่ใช่ 16/18 เมื่อโจทย์เน้นว่าเก็บ TZ ไม่พอ ผลลบจึงไม่มีน้ำหนักพอให้รอ",
summary=[
"HPV <b>16 หรือ 18 บวก → colposcopy</b> เสมอ แม้ cytology ปกติ (RTCOG 2568, ASCCP 2019)",
"HPV ชนิดอื่นบวก + <b>NILM ที่เชื่อถือได้ → co-test 1 ปี</b>; ยังบวกซ้ำ → colposcopy",
"<b>Unsatisfactory + HPV บวก</b>: ตรวจ cytology ซ้ำ 2–4 เดือน หรือ colposcopy ก็ได้",
"<b>ขาด TZ component</b> ไม่เท่ากับ unsatisfactory: ถ้าเซลล์ squamous มากพอยังรายงานเป็น NILM ได้",
"NILM ที่ขาด TZ ในหญิงอายุ ≥30 ซึ่ง <b>HPV ลบ</b> → กลับไปคัดกรองตามรอบปกติได้",
"Unsatisfactory 2 ครั้งติดกัน → <b>colposcopy</b> เพราะอาจมีเลือดหรือเนื้อตายจากรอยโรคบัง",
"เก็บให้ได้ TZ: หมุนอุปกรณ์รอบ <b>SCJ</b> และใช้ <b>endocervical brush</b> ในหญิงที่ SCJ อยู่ใน canal"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลาง</b> — ตรงคีย์รุ่นพี่และเหมาะถ้าถือว่าตัวอย่าง unsatisfactory แต่ถ้าหมายถึงแค่ขาด TZ component และไม่ใช่ HPV 16/18 แนวทางจะให้ <b>co-test 1 ปี (E)</b>",
mnemonic="<b>\"HPV บวก + Pap เชื่อไม่ได้ = ส่องดูเอง\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines (2019); RTCOG GY 68-038 Gynecologic Cancer Screening (2568); Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง 37 ปี cytology unsatisfactory เพราะเลือดบัง HPV ลบ → <b>เก็บ cytology ซ้ำ 2–4 เดือน</b>",
"หญิง 42 ปี ไม่มีอาการ NILM แต่ไม่มี endocervical cell และ HPV ลบ → <b>คัดกรองตามรอบปกติ</b>",
"หญิง 33 ปี HPV 16 บวก cytology เป็น NILM และตัวอย่างสมบูรณ์ → <b>colposcopy</b>",
"หญิง 45 ปี HPV ชนิดอื่นบวกซ้ำที่ 1 ปี cytology NILM → <b>colposcopy</b>"])
S('SI126|Ro411–412|8',m,
tail="ไฟล์เฉลย B พร้อมหมายเหตุว่า <b>\"If the specimen is truly unsatisfactory and HPV is positive, colposcopy is acceptable\"</b>",
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลาง</b> — หมายเหตุในไฟล์เองแยก absent TZ ออกจาก unsatisfactory คำว่า \"inadequate\" ในโจทย์จึงเป็นจุดตัดสิน ถ้าตีความว่าแค่<b>ขาด TZ component</b> ช้อย E ก็มีเหตุผลรองรับ")

F('SI124|Ro401–402|18',
interp="Pap เป็น <b>HSIL แต่ไม่มี endocervical/TZ cell</b> → ต้องตัดสินว่าความไม่สมบูรณ์ของตัวอย่างลบล้างผลผิดปกติหรือไม่ ถามขั้นต่อไปที่<b>ไม่ทำให้รอยโรคร้ายแรงหลุด</b>",
why="การขาด TZ cell ลดความน่าเชื่อถือของ<b>ผลลบ</b> เพราะอาจเก็บไม่โดนรอยโรค แต่ไม่ลดน้ำหนักของ<b>ผลบวก</b> เมื่อพบเซลล์ HSIL แล้วแปลว่ามีรอยโรคจริงที่ใดที่หนึ่ง โอกาสเป็น CIN 3+ สูงเกินเกณฑ์ 4% มาก จึงต้อง <b>colposcopy</b> พร้อม directed biopsy และเก็บ endocervical sampling เพราะ TZ อาจอยู่ใน canal การเก็บ Pap ซ้ำแล้วได้ผลปกติก็ยังยกเลิก HSIL เดิมไม่ได้",
tail="ไฟล์เฉลย D สรุปว่า <b>\"any HSIL → colposcopy\"</b>",
wrong=dict(
A="เก็บ Pap ซ้ำเพื่อให้ได้ endocervical cell ทำให้เสียเวลา เพราะ<b>ผล HSIL ใช้ได้แล้ว</b> — จะถูกถ้าเป็นหญิง 28 ปี cytology <b>unsatisfactory เซลล์น้อยเกินไป</b> ไม่พบเซลล์ผิดปกติ และไม่มีผล HPV",
B="นัด 3 ปีใช้กับคนเสี่ยงต่ำ ขณะที่ HSIL มี<b>โอกาสพบ CIN 3 ในขณะนั้นสูงมาก</b> — จะถูกถ้าเป็นหญิง 34 ปี cytology เป็น <b>ASC-US และ hr-HPV ลบ</b> ซึ่งแนวทางให้ตรวจซ้ำที่ 3 ปี",
C="ตัดมดลูกจาก cytology อย่างเดียวเสี่ยง<b>ผ่าไม่พอถ้าเป็นมะเร็ง</b> และเกินจำเป็นถ้าเป็น CIN — จะถูกถ้าเป็นหญิง 48 ปี cone พบ <b>AIS ขอบปลอดโรค</b> มีบุตรพอแล้ว",
E="HPV ไม่ใช้คัดแยก HSIL เพราะ<b>แม้ HPV ลบความเสี่ยงยังเกินเกณฑ์ส่องกล้อง</b> — จะถูกถ้าเป็นหญิง 36 ปี NILM ที่<b>HPV ชนิดอื่นบวก</b> ไม่ใช่ 16/18 ต้องตรวจซ้ำ 1 ปี"),
trap="ประโยค <b>\"no endocervical/transformation zone cells\"</b> ชวนให้คิดว่าตัวอย่างใช้ไม่ได้ต้องเก็บใหม่ — จำว่า <b>ตัวอย่างไม่ครบทำให้ผลลบน่าสงสัย</b> แต่ไม่ทำให้ผลบวกหายไป เจอ HSIL เมื่อใดเดินหน้าส่องกล้อง",
summary=[
"HSIL ทุกรายต้องไป <b>colposcopy</b> ไม่ว่าอายุเท่าใด ผล HPV เป็นอย่างไร หรือมี TZ cell ครบหรือไม่",
"HSIL ในหญิงไม่ตั้งครรภ์อายุ ≥25 ปี: เลือก <b>LEEP โดยไม่รอชิ้นเนื้อได้</b> และแนะนำเมื่อ HPV 16 บวก",
"อายุ <b>&lt;25 ปีหรือตั้งครรภ์</b>: ต้องทำ colposcopy ก่อน ห้าม LEEP โดยไม่มีชิ้นเนื้อ",
"Colposcopy ใน HSIL ต้องดู <b>SCJ ครบและเก็บ ECC</b> ยกเว้นตั้งครรภ์",
"ไม่พบรอยโรคหลัง HSIL: ทบทวนสไลด์ แล้วเลือก <b>diagnostic excision</b> หรือติดตามใกล้ชิด",
"NILM ที่ขาด TZ: อายุ ≥30 <b>HPV ลบ</b> คัดกรองตามรอบได้; ไม่ทราบ HPV → ส่งตรวจ HPV",
"TZ เลื่อนเข้าใน canal ใน<b>วัยหมดระดู</b>และหลัง LEEP จึงเก็บ endocervical cell ได้ยาก"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — RTCOG 68-038 และ ASCCP 2019 ให้ส่องกล้อง HSIL ทุกราย และไม่มีแนวทางใดให้เก็บซ้ำเพราะขาด TZ cell ถ้า<b>เซลล์ผิดปกติชัดแล้ว</b>",
mnemonic="<b>\"ขาด TZ: ผลลบน่าสงสัย ผลบวกยังจริง\"</b>",
guide="RTCOG GY 68-038 Gynecologic Cancer Screening (2568); ASCCP Risk-Based Management Consensus Guidelines (2019); Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง 32 ปี HSIL และ HPV 16 บวก ไม่ตั้งครรภ์ มีบุตรพอแล้ว → <b>expedited LEEP ได้</b>",
"หญิง 22 ปี คัดกรองครั้งแรกได้ผล HSIL ไม่ตั้งครรภ์ → <b>colposcopy + biopsy ไม่ทำ LEEP เลย</b>",
"หญิงท้อง 12 สัปดาห์ ผล Pap เป็น HSIL → <b>colposcopy ตัดเมื่อสงสัย invasion ไม่ทำ ECC</b>",
"หญิง 55 ปี HSIL ส่องแล้วเห็น SCJ ไม่ครบ ไม่พบรอยโรค → <b>diagnostic excision</b>"])

F('SI124|Ro407–408|1',
interp="Pap รายงาน <b>ASC-H</b> (atypical squamous cells, cannot exclude HSIL) — ถามการจัดการตามแนวทาง จุดสำคัญคือต้องแยกจาก <b>ASC-US</b> ที่ใช้ HPV คัดก่อนได้",
why="ASC-H แปลว่าเห็นเซลล์ผิดปกติที่<b>ตัด HSIL ออกไม่ได้</b> แต่ลักษณะไม่ครบพอจะเรียก HSIL โอกาสพบ CIN 2–3 จึงสูงกว่า ASC-US และ LSIL มาก แนวทางให้ <b>colposcopy ทุกราย</b> โดยไม่รอผล HPV เพราะถึง HPV ลบก็ยังมีโอกาสเป็น CIN 3 หรือมะเร็งเหลืออยู่ในระดับที่ปล่อยไม่ได้ เมื่อส่องให้ตัดชิ้นเนื้อจุดที่น่าสงสัยและประเมิน endocervical canal ร่วมด้วย",
tail="ไฟล์เฉลย C เขียนว่า <b>\"ASC-H → colposcopy regardless of HPV result\"</b>",
wrong=dict(
A="ตัดมดลูกจากผลเซลล์ที่ยังก้ำกึ่งคือ<b>รักษาก่อนวินิจฉัย</b> ถ้าเป็นมะเร็งก็ผ่าไม่พอ — จะถูกถ้าเป็นหญิง 47 ปี มีบุตรพอแล้ว cone พบ <b>SCC stage IA1 ไม่มี LVSI</b> ขอบปลอดโรค",
B="Estrogen ช่วยให้เซลล์ฝ่อกลับมาอ่านง่ายขึ้น แต่ใช้ใน<b>ผลก้ำกึ่งระดับต่ำ</b> ไม่ใช้เลื่อนการส่องใน ASC-H — จะถูกถ้าเป็นหญิง 64 ปี ช่องคลอดแห้งบาง ผล <b>ASC-US จาก atrophy</b>",
D="Reflex HPV คัดแยกได้ดีใน ASC-US แต่ ASC-H ที่ <b>HPV ลบก็ยังต้องส่อง</b> ผลจึงไม่เปลี่ยนแผน — จะถูกถ้าเป็นหญิง 33 ปี cytology เป็น <b>ASC-US</b> และตรวจ HPV จากตัวอย่างเดิมได้",
E="รอ 12 เดือนทั้งที่ยังตัด HSIL ไม่ได้ทำให้ <b>CIN 3 หรือมะเร็งวินิจฉัยช้า</b> — จะถูกถ้าเป็นหญิง 23 ปี ผล <b>ASC-US ครั้งแรก</b> ซึ่ง ASCCP ให้ตรวจ cytology ซ้ำใน 1 ปี"),
trap="เห็นคำขึ้นต้นว่า <b>ASC</b> แล้วใช้แผนของ ASC-US คือ reflex HPV — ให้ดูตัวท้าย: <b>US = undetermined → ถาม HPV ก่อน</b> ส่วน <b>H = high grade ยังตัดไม่ได้ → ส่องเลย</b> ไม่ว่าผล HPV จะเป็นอะไร",
summary=[
"<b>ASC-H, HSIL, AGC → colposcopy ทุกราย</b> ไม่ใช้ผล HPV เป็นตัวตัดสินว่าจะส่องหรือไม่ (RTCOG 2568)",
"<b>ASC-US อายุ ≥25 ปี</b>: ตรวจ HPV ก่อน บวก → colposcopy; ลบ → co-test ใน 3 ปี",
"<b>LSIL ≥25 ปี</b>: HPV บวกหรือไม่ทราบ → colposcopy; HPV ลบ → ซ้ำ 1 ปี",
"อายุ &lt;25 ปี: ASC-US/LSIL ตรวจ cytology ซ้ำได้ แต่ <b>ASC-H/HSIL ยังต้องส่อง</b>",
"ASC-H ในวัยหมดระดูอาจเกิดจาก <b>atrophy</b> แต่ก็ยังต้องแยก HSIL ด้วยการส่องกล้องก่อน",
"ASC-H ไม่ใช่ข้อบ่งชี้ <b>LEEP ทันที</b>โดยทั่วไป ต้องได้ชิ้นเนื้อก่อน ต่างจาก HSIL ที่ทำได้ในบางราย",
"ส่องแล้วไม่พบ CIN 2+: <b>ติดตามด้วย HPV-based test ที่ 1 ปี</b> เมื่อเห็น SCJ ครบและ ECC ลบ"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — RTCOG GY 68-038 ระบุ ASC-H/HSIL/AGC ให้ colposcopy ทุกราย และ ASCCP 2019 ตรงกัน ช้อย D หลอกได้มากที่สุดเพราะเป็น<b>แผนที่ถูกของ ASC-US</b>",
mnemonic="<b>\"H = High → ส่อง · US = Unsure → ถาม HPV\"</b>",
guide="RTCOG GY 68-038 Gynecologic Cancer Screening (2568); ASCCP Risk-Based Management Consensus Guidelines (2019); Williams Gynecology 4th ed. (2020) — Preinvasive lesions",
variants=[
"หญิง 35 ปี co-test ได้ ASC-H แต่ HPV ลบ ควรทำอะไร → <b>colposcopy เหมือนเดิม</b>",
"หญิง 29 ปี ไม่ตั้งครรภ์ ผล ASC-US และ HPV 16 บวก → <b>colposcopy + directed biopsy</b>",
"หญิง 23 ปี คัดกรองครั้งแรกได้ ASC-H → <b>colposcopy ไม่รอตรวจซ้ำแบบ ASC-US</b>",
"หญิง 41 ปี HIV ผล ASC-US แต่ hr-HPV ลบ ใช้แนวทาง RTCOG 66-029 ควรนัดอย่างไร → <b>co-test ซ้ำใน 1 ปี</b>"])

m='SI127|Ro411–412|20'
F(m,
interp="Cytology เป็น <b>HSIL ที่มีลักษณะสงสัย invasion</b> โดยไม่บอกว่ามีก้อน — ถามขั้นต่อไป ต้องหา<b>หลักฐานทางพยาธิ</b>ว่าเป็น CIN 3 หรือมะเร็งลุกลาม ด้วยวิธีที่ไม่ข้ามขั้น",
why="Cytology บอกความผิดปกติของเซลล์ แต่<b>ไม่เห็น basement membrane</b> จึงยืนยัน invasion ไม่ได้ ขั้นแรกคือ <b>colposcopy</b> หา atypical vessel แผล หรือผิวขรุขระ แล้วตัดจุดที่แย่ที่สุด ถ้าชิ้นเนื้อเป็นมะเร็งก็จัดระยะและรักษาได้เลยโดยไม่ต้องทำ cone ให้เสียเลือดหรือรบกวนการผ่าตัด ถ้าชิ้นเนื้อได้แค่ CIN 3 หรือไม่พบรอยโรค จึงทำ <b>diagnostic excision</b> เพื่อตัด invasion ออก",
tail="ไฟล์เฉลย E ระบุว่าให้ <b>\"avoid unnecessary conization\"</b>",
wrong=dict(
A="Pap ซ้ำ 6 เดือนไม่เพิ่มข้อมูลเรื่อง invasion และ<b>เสียเวลาในโรคที่อาจเป็นมะเร็ง</b> — จะถูกถ้าเป็นหญิง 22 ปี ผล <b>ASC-US ครั้งแรก</b> ซึ่ง RTCOG ให้ตรวจ cytology ซ้ำทุก 6 เดือน 2 ครั้ง",
B="Diagnostic cone ได้พยาธิครบ แต่ข้ามการส่องอาจ<b>ตัดผ่านก้อนมะเร็ง</b>ที่ biopsy ชิ้นเล็กก็พอ — จะถูกถ้าเป็นหญิง 45 ปี ส่องกล้องแล้ว<b>ไม่พบรอยโรค เห็น SCJ ไม่ครบ</b> แต่ cytology ยังสงสัยมะเร็ง",
C="Therapeutic cone ใช้รักษา CIN 2–3 หรือ IA1 ที่<b>รู้พยาธิแล้ว</b> ตอนนี้ยังไม่รู้ว่าลึกเพียงใด — จะถูกถ้าเป็นหญิง 33 ปี อยากมีบุตร <b>ชิ้นเนื้อเป็น CIN 3</b> และกล้องไม่มีลักษณะ invasion",
D="Radical hysterectomy ต้องมี<b>ผลชิ้นเนื้อและระยะโรคก่อน</b> ถ้าเป็นแค่ CIN 3 จะเสีย parametrium โดยไม่จำเป็น — จะถูกถ้าเป็นหญิง 43 ปี SCC ยืนยันแล้ว <b>ก้อน 2.5 cm (IB2)</b> node ปกติ"),
trap="คำว่า <b>\"suspicious for invasion\"</b> ดึงให้เลือก conization ทันที เพราะจำว่าใช้แยก microinvasion — cone เป็นขั้น<b>หลังส่องกล้อง</b>เมื่อชิ้นเนื้อไม่ให้คำตอบ ถ้าส่องเห็นรอยโรคชัด punch biopsy ก็พอ",
summary=[
"Cytology สงสัย invasion → <b>ตรวจด้วย speculum</b> เห็นก้อนตัดเลย ไม่เห็นก้อน → colposcopy + biopsy",
"ลักษณะ invasion ในกล้อง: <b>atypical vessel, แผล, ผิวนูนขรุขระ, เลือดออกง่าย</b>",
"Biopsy เป็น<b>มะเร็งลุกลามชัด → staging</b> แล้วเลือกรักษา ไม่ต้องทำ cone เพิ่ม",
"Biopsy เป็น CIN 3 หรือ microinvasion → <b>cone วัดความลึก</b> และดู LVSI",
"<b>IA1 ≤3 mm · IA2 &gt;3–5 mm</b> ต้องวัดจากชิ้น cone ที่ได้รอยโรคครบ ไม่ใช้ punch",
"ห้ามทำ <b>ablation</b> (cryotherapy, laser) เมื่อยังสงสัย invasion เพราะไม่เหลือเนื้อให้ตรวจ",
"<b>Expedited LEEP</b> ใน HSIL ใช้เมื่อเสี่ยง CIN 3+ สูงมาก แต่ถ้าสงสัยมะเร็งควรส่องและตัดชิ้นเนื้อก่อน"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ลำดับ colposcopy ก่อน cone ตรงแนวทาง บันทึกท้ายเฉลยบอกว่าชุดจริงเป็น<b>หญิง 35 ปี nulliparous</b> มีช้อย review slide ด้วย อายุและการไม่มีบุตรยิ่งหนุนให้เลี่ยง cone ก่อน",
mnemonic="<b>\"สงสัยลุกลาม: ส่อง → ตัด → ยังไม่ชัดจึง cone\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines (2019); NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); Berek & Novak's Gynecology 17th ed. (2025) — Intraepithelial disease of the cervix",
variants=[
"หญิง 48 ปี ชิ้นเนื้อจากกล้องเป็น SCC ลุกลามลึกกว่า 5 mm → <b>staging ไม่ต้องทำ cone</b>",
"ชิ้นเนื้อเป็น CIN 3 สงสัย microinvasion หญิง 35 ปี อยากมีบุตร → <b>cone วัดความลึก</b>",
"Cone พบ SCC ลึก 2 mm ไม่มี LVSI ขอบปลอดโรค อยากมีบุตร → <b>ติดตามได้ ไม่ต้องตัดมดลูก</b>",
"Cone พบลึก 4 mm กว้าง 6 mm → <b>stage IA2</b> ต้องประเมิน pelvic node"])
S('SI126|Ro415–416|14',m,
tail="ไฟล์เฉลย E ให้ <b>\"colposcopy with biopsy of any visible lesion\"</b>",
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — SI126 มีทั้ง diagnostic cone (B) และ therapeutic cone (C) เป็นตัวหลอก B ผิดเพราะระบุว่า <b>\"without colposcopy\"</b> ถ้าส่องแล้วชิ้นเนื้อไม่ชัด cone จะเป็นขั้นถัดไปที่ถูก")
save('N07_3')
