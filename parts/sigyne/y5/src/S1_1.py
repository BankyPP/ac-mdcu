import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
m='SI130|Ro405–406|1'
B(m,['แผลส่วนล่างติดกระเพาะปัสสาวะ','ureter บาดเจ็บตอนตัดมดลูก','ผ่าตัด urethral diverticulum, sling','ไม่ใช่ทางเดินปัสสาวะ','ชนิดบ่อยสุดทั้งโลก = VVF','double-dye test','creatinine ในน้ำจากช่องคลอดสูงกว่าเลือดมาก','CT urography หา ureter บาดเจ็บร่วม','คาสายสวนระบายต่อเนื่อง','รอ 6–12 สัปดาห์','ไม่ตึง เลือดเลี้ยงดี เย็บหลายชั้น','ureterovaginal fistula','vesicouterine fistula','คาสายสวนปัสสาวะก่อน','rectovaginal fistula'])
S('SI133|Ro406|25',m,
 interp='ถาม <b>genitourinary (GU) fistula ที่พบบ่อยที่สุด</b> โดยไม่ระบุประเทศหรือสาเหตุ → ต้องรู้ว่าอวัยวะปัสสาวะส่วนใดอยู่ชิดช่องคลอดและบาดเจ็บง่ายที่สุด และต้องตัดรูทะลุที่เชื่อมกับ<b>ลำไส้ตรง</b>ออกก่อน',
 trap='เลือก ureterovaginal เพราะจำได้ว่า ureter เสี่ยงบาดเจ็บใน hysterectomy — จริงแต่<b>กระเพาะปัสสาวะ</b>บาดเจ็บบ่อยกว่า · อีกจุดคือช้อยชื่อคล้ายกัน ให้แปลคำหน้า: <b>vesico = กระเพาะปัสสาวะ</b> · uretero = ท่อไต · recto = ลำไส้ตรง',
 wrong=dict(A='Uterovesical (vesicouterine) fistula เชื่อมมดลูกกับกระเพาะปัสสาวะ มักเกิด<b>หลังผ่าคลอด</b> มี cyclic hematuria (menouria) · ไม่มีสถานการณ์ใดที่พบบ่อยที่สุด เพราะเป็นเพียงส่วนน้อยของ GU fistula ทั้งหมด',
  C='Uterorectal fistula เชื่อม<b>มดลูกกับลำไส้ตรง</b> พบน้อยมาก มักตามหลัง diverticulitis มะเร็ง หรือการฉายรังสี · ไม่มีสถานการณ์ใดที่เป็นคำตอบ เพราะไม่ได้เชื่อมกับทางเดินปัสสาวะ จึงไม่ใช่ GU fistula'),
 tail='รุ่นพี่กากบาทและขีดเส้นใต้ vesicovaginal fistula พร้อมเขียน <b>"VV"</b> วงไว้ ตรงกับไฟล์รวม',
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — รุ่นพี่เลือก vesicovaginal fistula และเขียน <b>"VV"</b> ตรงกับไฟล์รวม · โจทย์ rotate นี้ไม่ระบุประเทศ แต่ VVF เป็นอันดับหนึ่งทั้งในประเทศรายได้สูงและต่ำ คำตอบจึงไม่เปลี่ยน')
R('SI133|Ro406|25',rec='ตัวพิมพ์: 25. Most common GU fistula · ช้อย 1. Uterovesical fistula 2. Ureterovaginal fistula 3. Uterorectal fistula 4. Vesicovaginal fistula 5. Rectovaginal fistula · ไม่มีลายมือหรือไฮไลต์',
 key_='ตัวพิมพ์: โจทย์และช้อยเหมือนไฟล์ที่ rotate จด · ลายมือ: กากบาทที่เลข 4 และขีดเส้นใต้ “Vesicovaginal fistula” · เขียน “VV” ตัวใหญ่วงกลมล้อมไว้กลางช่องโจทย์ · บรรทัดล่างของช่องมีลายมืออีกแถว “[อ่านไม่ออก] → [อ่านไม่ออก] … PID” ถูกตัดขอบ อ่านได้ชัดแค่คำว่า PID')
S('SI132|Ro407|26',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ rotate นี้ที่ตอบ <b>vesicovaginal</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงทั้งไฟล์และรุ่นพี่ โดย recall จดช้อยได้ 3 ตัวคือ urethrovaginal, vesicovaginal, ureterovaginal · ใน 3 ตัวนี้ <b>VVF พบบ่อยที่สุด</b>ชัดเจน ช้อยที่เติมเข้ามาจึงไม่กระทบคำตอบ')
S('SI131|Ro411–412|18',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>vesicovaginal</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — รุ่นพี่ตอบ vesicovaginal ตรงไฟล์ · recall ชุดนี้มี <b>enterovaginal และ colovaginal</b> เป็นตัวลวงด้วย ทั้งคู่เชื่อมกับลำไส้ จึงไม่ใช่ urogenital fistula ตั้งแต่ต้น')

m='SI130|Ro405–406|2'
B(m,['ผนังหน้าจึงเป็นแค่ stage 1','ผนังหน้าไม่พ้น hymen เลย','จึงเป็น stage 1 และไม่ใช่จุดนำ','Compartment ถูกแต่ stage ผิด','หาเลขบวกมากสุด','จุดต่ำสุดสูงกว่า −1','≥ +(TVL−2)','ค่าได้แค่ −3 ถึง +3','ไม่มีเมื่อตัดมดลูกแล้ว','gh = กลาง urethral meatus ถึงขอบหลัง hymen','ต้องใช้นิ้วดันช่องคลอดช่วยถ่าย','complete eversion','vault prolapse stage 3','stage 0','posterior colporrhaphy'])
S('SI133|Ro403|4',m,tail='ไฟล์เฉลยรุ่นพี่พิมพ์แดงที่ posterior stage 3 และตีกรอบ Ap/Bp ว่า <b>"Posterior stage 3"</b>',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — รุ่นพี่แยกตารางเป็น anterior stage 1, apical stage 1, <b>posterior stage 3</b> ตรงเกณฑ์ POP-Q ทุกช่อง · ไฟล์ rotate ให้แค่ตารางตัวเลขไม่มีชื่อจุด จึงต้องจำตำแหน่งช่องเอง: แถวบน Aa Ba C, แถวล่าง Ap Bp D')
R('SI133|Ro403|4',rec='ตัวพิมพ์: 4. (31.) A 65-year-old woman came to Siriraj Hospital with presented with a feeling of a bulging protuding through her vaginal opening with dragging and constipation. POP-Q examination revealed prolapse as shown. What is the most likely diagnosis ? · ตาราง 3×3 (ตัวเลขเขียนมือ ไม่มีชื่อจุด): แถวบน −2 | −2 | −2 · แถวกลาง 4 | 2 | 6 · แถวล่าง +2 | +2 | −4 · ช้อย A. anterior compartment prolapse stage 2 B. anterior compartment prolapse stage 3 C. apical compartment prolapse stage 2 D. posterior compartment prolapse stage 2 E. posterior compartment prolapse stage 3',
 key_='ตัวพิมพ์: โจทย์และช้อยเหมือนไฟล์ที่ rotate จด · ไฮไลต์เหลือง “bulging protuding through her vaginal opening with dragging and constipation” · ช้อย E. posterior compartment prolapse stage 3 พิมพ์สีแดง (คำตอบ) · ตารางตีกรอบสี: Aa/Ba (−2, −2) กรอบเขียว “Anterior stage 1” · C และ D (−2, −4) กรอบฟ้า “Apical stage 1” · Ap/Bp (+2, +2) กรอบม่วง “Posterior stage 3”<br>คำอธิบายพิมพ์: stage 0 คือไม่หย่อนเลย (ตัวอย่าง ถ้า TVL=6 cm: anterior stage 0: Aa -3, Ba -3 · posterior stage 0: Ap -3, Bp -3 · Apical stage 0: C -4, D -6) · stage 1 คือหย่อนนิดหน่อย แต่ยังไม่ใช่ -1,0,+1 · stage 2 คือ -1,0,+1 · stage 3 คือหย่อนมากกว่า -1,0,+1 แต่ยังไม่ถึงเกณฑ์ stage 4 · stage 4 คือ หย่อนทั้งหมด หรือหย่อน TVL-2 cm ขึ้นไป (ตัวอย่าง ถ้าหย่อนทั้งหมดและ TVL=6 cm: anterior stage 4: Aa +3, Ba +6 · posterior stage 4: Ap +3, Bp +6 · Apical stage 4: C +6, D +6)<br>หลัก: จำ stage 0, 2, 4 ให้ได้ ถ้าไม่เข้าเกณฑ์ก็เป็น stage ระหว่างนั้น และให้เลือก compartment ที่หย่อนมากที่สุด (stage สูงที่สุด หรือถ้า stage เท่ากันให้เลือกอันที่บวกมากกว่า) · “รูปนี้เข้าใจง่ายย”<br>รูปที่แปะ: ภาพเทียบ POP-Q 2 แบบ · B Complete Vaginal Vault Eversion: Aa +3, Ba +8, C +8 / gh 4.5, pb 1.5, tvl 8 / Ap +3, Bp +8, D -- · A Normal Support of Uterine Cervix: Aa −3, Ba −3, C −8 / gh 2, pb 3, tvl 10 / Ap −3, Bp −3, D −10<br>ลายมือ: ชี้ D ของรูป B ว่า “ตัดมดลูก ไม่มีจุด D &amp; เอา vaginal stump วัดเป็นจุด C” · รูป A วง Aa −3 “ไม่หย่อนเลย” · Ba “ถ้าไม่หย่อนเลย Ba = Aa” · C “คยาว cervix” · วง tvl 10 · Bp “ไม่หย่อน Bp = Ap” · ขีดเส้นม่วงแบ่งแนว hymen ระหว่างสองรูป')

m='SI130|Ro405–406|3'
B(m,['เชื้อประจำถิ่นที่โตเกิน','กลุ่มตุ่มน้ำแตกเป็นแผลตื้นที่เจ็บมาก','เกิดที่ endocervix','เยื่อบุไม่อักเสบจึงไม่ค่อยคัน','STI + คัน + ตกขาวเหลืองเขียวเป็นฟอง','เพียงราว 2%','NAAT ไวสุด','metronidazole 500 mg วันละ 2 ครั้ง 7 วัน','ตรวจซ้ำที่ 3 เดือน','HIV, syphilis, gonorrhea และ Chlamydia','ติดซ้ำจากคู่นอน','metronidazole 500 mg bid 7 วัน','ส่ง NAAT','metronidazole 2 g ครั้งเดียว'])
S('SI131|Ro409–410|3',m,tail='ไฟล์เฉลย E ตรงกับ recall ที่จำได้คำเดียวว่า <b>trichomoniasis</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลาง</b> — recall จำได้แค่คำว่า <b>trichomoniasis</b> โจทย์และช้อยเต็มมาจากปีอื่น จึงยืนยันได้แค่คำตอบ · อาการคันอย่างเดียวยังแยก candidiasis ไม่ได้ เวชปฏิบัติจริงต้องวัด pH และส่องกล้องหรือส่ง NAAT')
S('SI129|Ro415–416|20',m,tail='ไฟล์เฉลย E เขียนเหตุผลว่า <b>"points to an STI"</b> (rotate นี้ไม่มีบันทึกรุ่นพี่)',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลาง</b> — ไม่มีบันทึกรุ่นพี่ของ rotate นี้ อิงเฉลยไฟล์อย่างเดียว · เหตุผลหลักคือใน 5 ช้อย มี <b>trichomoniasis</b> ตัวเดียวที่เป็นทั้ง STI และทำให้คันในช่องคลอด · ข้อมูลที่ขาดคือ pH กับ wet mount')
S('SI128|Ro401–402|22',m,tail='ไฟล์เฉลย E โดยเตือนว่า <b>"Candidiasis also causes itching"</b> (ไม่มีบันทึกรุ่นพี่)',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลาง</b> — ผู้เขียนโจทย์เน้น unprotected intercourse จึงต้องการ <b>STI ที่ทำให้คัน</b> · คู่แข่งจริงคือ A เพราะ candidiasis พบบ่อยกว่าในคนที่คัน แต่ไม่ต้องอาศัยประวัติเพศสัมพันธ์ ปีนี้ไม่มีบันทึกรุ่นพี่ให้เทียบ')

m='SI130|Ro405–406|5'
B(m,['รูปที่ยังไม่แตกตัวซึมผ่านเยื่อหุ้มเซลล์','pH &gt;4.5 เป็นสัญญาณ','สายพันธุ์ที่สร้าง H2O2','แย่งตำแหน่งยึดเกาะ','lactic acid → pH ต่ำ','ขาด estrogen จึง pH สูง','iners ปกป้องได้อ่อนกว่า','ยาปฏิชีวนะ, สวนล้างช่องคลอด','เสี่ยง BV','จำเพาะ มีความจำ','ไม่แนะนำ lactobacillus/probiotic','ไม่ต้องรักษา','ขาด estrogen','ไม่มีกรดปกป้อง','ไม่แนะนำ'])
S('SI132|Ro403|14',m,tail='ไฟล์เฉลย E ตรงกับรุ่นพี่ที่จดว่า "เหมือนข้อสอบเก่า" และตอบ <b>adaptive immunity</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — รุ่นพี่จดว่าช้อยตรงกับข้อสอบเก่าและตอบ <b>adaptive immunity</b> เหมือนกัน · A กับ B เป็นเรื่องเดียวกัน (กรดแล้วทำให้ pH ต่ำ) จึงตัดทิ้งพร้อมกันได้ เหลือตัดสินระหว่าง D กับ E')
S('SI131|Ro405–406|3',m,tail='ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตอบ <b>adaptive immune system</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — recall มี 4 ช้อยคือ adaptive immune system, H2O2, lactic acid, biofilm รุ่นพี่ตอบตัวแรก · อีกสามตัวเป็น<b>สิ่งที่แบคทีเรียสร้างเองที่ผิวเยื่อบุ</b> ข้อที่ไม่เข้าพวกจึงมีตัวเดียว')

m='SI130|Ro405–406|7, 16'
B(m,['การเสียกำแพง cervical mucus','ทางหลักที่ได้รับ gonococcus และ Chlamydia','mucus plug หลุด ปากมดลูกเปิด','polymicrobial','mucus barrier เสีย','อายุ &lt;25 ปี, หลายคู่นอน','3 สัปดาห์แรกหลังใส่','ฮอร์โมนคุมกำเนิดที่ทำให้มูกข้น','อย่างน้อย 1 ข้อ','นาน 14 วัน','ไม่ดีขึ้นใน 72 ชม.','โดยไม่ต้องถอด IUD ทันที','PID ยังเป็นไปได้','ectopic pregnancy','TOA'])
S('SI129|Ro401–402|X7',m,tail='คีย์รุ่นพี่ตอบ cervical mucus แต่ไฟล์เฉลย E',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> แม้<b>คีย์รุ่นพี่</b>ตอบ cervical mucus — recall เขียนแค่ "cervical mucus" ซึ่งถ้าอ่านว่ามูกปกติก็เป็นตัวป้องกันจริง · ช้อย A ในเว็บเขียนว่า <b>disruption</b> คือมูกเสีย จึงเป็นกลไกของ PID')

m='SI130|Ro405–406|8'
B(m,['ใช้เมื่อเข้าสู่วัยสาวช้า','เต้านมไม่ขึ้นและ FSH สูง','gonad ที่มีสาย Y','เลือดคั่งเพิ่มทุกเดือน','imperforate hymen → hymenectomy','แบบอุดตันของทางเดินสืบพันธุ์หญิงที่พบบ่อยที่สุด','ปัสสาวะไม่ออก ท้องผูก ปวดหลัง','transverse vaginal septum','หลังเริ่มมี estrogen','ห้ามเจาะดูด','โอกาสมีบุตรมักปกติ','imperforate hymen','mucocolpos','septate hymen','ให้ยาปฏิชีวนะ'])
S('SI130|Ro407–408|24',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>hymenectomy</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — recall ของ Ro407–408 จดช้อยได้ครบทั้ง 5 ตัวและรุ่นพี่ตอบ <b>hymenectomy</b> · ช้อย E เป็นตัวลวงที่ใกล้สุด เพราะ US ช่วยยืนยันได้จริง แต่คำว่า observation ทำให้ผิด')
S('SI132|Ro408|19',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>hymenectomy</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — รุ่นพี่ตอบ hymenectomy ตรงไฟล์ · recall ปีนี้จดอายุ <b>16 ปี</b> ไม่ใช่ 15 ปี ซึ่งไม่เปลี่ยนการรักษา เพราะตัดสินจากเยื่อสีน้ำเงินโป่งและอาการปวดเป็นรอบ ไม่ใช่จากอายุ')
S('SI129|Ro409–410|16',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>hymenectomy</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — recall จดอาการหลักครบ (<b>cyclic pain, bluish mass</b>, หา introitus ไม่เจอ) แม้ไม่แน่ใจเรื่องอายุและจำช้อยได้แค่ hymenectomy กับ chromosome · โครโมโซมไม่จำเป็นเพราะลักษณะเพศปกติ')
S('SI128|Ro403–404|11',m,tail='ไฟล์เฉลย C ตรงกับช้อยต้นฉบับที่จดว่าตอบ <b>hymenectomy</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ช้อยต้นฉบับครบ 5 ตัวและตอบ hymenectomy · ต้นฉบับเขียนช้อยสุดท้ายแค่ <b>TAS</b> ส่วนเว็บเติม observation ถึงเป็น TAS อย่างเดียวก็ยังเป็นการตรวจ ไม่ใช่การรักษาที่ถาม')

m='SI130|Ro405–406|10'
B(m,['เคลื่อนที่น้อย','normal forms &lt;4%','&lt;16 ล้าน/mL','ไม่มีตัวอสุจิ = azoospermia','เข้มข้น 16 ล้าน/mL','งดหลั่ง 2–7 วัน','FSH, testosterone','CBAVD','Y microdeletion','รักษาด้วย gonadotropin','ส่ง karyotype','vasectomy reversal','หยุด testosterone','cryptozoospermia'])
ol='Oligozoospermia = มีอสุจิแต่<b>ความเข้มข้น &lt;16 ล้าน/mL</b> (WHO 2021) ไม่ใช่ศูนย์ ถ้า &lt;5 ล้าน/mL ควรตรวจ karyotype · จะถูกถ้าเป็นชาย 36 ปี คลำพบ varicocele ข้างซ้าย ผลตรวจได้ 8 ล้าน/mL ซ้ำ 2 ครั้ง'
S('SI132|Ro408|27',m,wrong=dict(A=ol),tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>azoospermia</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — เป็นนิยามตรงตัว รุ่นพี่จดว่าเป็นข้อสอบเก่าช้อยตรงกันและตอบ azoospermia · ตัวลวงที่ต้องระวังคือ D เพราะ <b>aspermia</b> แปลว่าไม่มีน้ำเชื้อออกมาเลย ไม่ใช่ไม่มีตัวอสุจิ')
S('SI131|Ro413–414|7',m,wrong=dict(A=ol),tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>azoospermia</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — recall มีช้อยครบ 5 ตัวและรุ่นพี่ตอบ azoospermia ตรงไฟล์ · ถามแค่คำศัพท์ แต่ก่อนใช้คำนี้กับผู้ป่วยจริงต้อง<b>ปั่นตะกอนแล้วส่องซ้ำ</b> และตรวจอย่างน้อย 2 ครั้ง')
save('S1_1')
