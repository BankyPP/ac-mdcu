import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro402|6'
F(K,
interp="ถามตรง ๆ ว่าข้อใดเป็น<b>ภาวะแทรกซ้อนของการติดเชื้อ Neisseria gonorrhoeae</b> → ใช้หลักว่าเชื้อติดที่ columnar epithelium ของ endocervix แล้ว<b>ลุกลามขึ้นบน</b>",
why="N. gonorrhoeae เกาะ <b>columnar epithelium</b> ของ endocervix, urethra และ rectum ด้วย pili ผู้หญิงราวครึ่งหนึ่งไม่มีอาการจึงไม่ได้รักษา · ช่วงมีระดูมูกปากมดลูกเปิดและเลือดเป็นอาหารเชื้อ เชื้อจึงขึ้นผ่าน endometrium ไปท่อนำไข่เกิด <b>acute salpingitis (แกนของ PID)</b> endotoxin ทำลาย cilia ทิ้งพังผืด → <b>มีบุตรยาก ectopic pregnancy ปวดเชิงกรานเรื้อรัง</b> · ลามต่อเป็น TOA และ perihepatitis ส่วนทางเลือดเกิด <b>disseminated gonococcal infection</b>",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ตอบ <b>\"Salpingitis ตัวเด่นเป็น chlamydia มากกว่า\"</b>",
wrong={
"A":"Vestibulitis คือ<b>เจ็บเฉพาะที่ vestibule เมื่อสัมผัส</b> เกี่ยวกับปลายประสาทไวเกินและกล้ามเนื้อเชิงกรานเกร็ง ไม่ใช่ผลของหนองใน — จะถูกถ้าเป็นหญิง 28 ปี เจ็บเมื่อสอด tampon นาน 1 ปี <b>cotton swab test บวก</b> และตรวจเชื้อลบทั้งหมด",
"C":"มะเร็งปากมดลูกเกิดจาก <b>high-risk HPV ที่ติดค้าง</b> หนองในเป็นเพียงตัวบอกพฤติกรรมเสี่ยงร่วม ไม่ได้ทำให้เซลล์กลายพันธุ์ — จะถูกถ้าเป็นภาวะแทรกซ้อนในหญิง 45 ปีที่ <b>HPV 16 บวกต่อเนื่องหลายปี</b>และไม่เคยตรวจคัดกรอง",
"D":"มะเร็งต่อม Bartholin <b>พบน้อยมาก</b> มักเป็นหญิงอายุเกิน 40 ปี หนองในทำให้เกิดได้แค่ bartholinitis หรือฝี — จะถูกถ้าเป็นหญิง 60 ปี <b>ก้อนแข็งติดแน่น</b>ที่ตำแหน่ง Bartholin โตช้า และพยาธิเป็น carcinoma",
"E":"Endometrial hyperplasia เกิดจาก <b>unopposed estrogen</b> การติดเชื้อทำให้เกิด endometritis ซึ่งเป็นการอักเสบ ไม่ใช่ต่อมงอกเกิน — จะถูกถ้าเป็นผลแทรกซ้อนของ <b>anovulation เรื้อรัง</b>ในหญิง 38 ปี BMI 36 เลือดออกกะปริบกะปรอย"},
trap="เห็นช้อย <b>Bartholin</b> แล้วคิดว่าใช่เพราะหนองในทำให้ต่อมนี้อักเสบได้ — แต่ช้อยเขียนว่า <b>carcinoma</b> ให้อ่านคำท้ายทุกช้อย แล้วเลือกข้อที่เป็น<b>การติดเชื้อลามขึ้นตามทางเดินสืบพันธุ์</b>",
summary=[
"ลำดับการลาม: <b>cervicitis → endometritis → salpingitis → TOA → peritonitis/perihepatitis</b>",
"ผลระยะยาวของ salpingitis: <b>tubal infertility, ectopic pregnancy, chronic pelvic pain</b> เสี่ยงเพิ่มทุกครั้งที่เป็นซ้ำ",
"GC-PID มักมาเร็ว <b>ไข้สูง ปวดมาก</b>; Chlamydia-PID มักอาการน้อยแต่ท่อเสียหายได้เท่ากัน",
"DGI: <b>tenosynovitis, dermatitis (ตุ่มหนอง), polyarthralgia</b> หรือ septic arthritis",
"ตรวจ: <b>NAAT</b> จาก vaginal/endocervical swab; Gram stain เห็น intracellular gram-negative diplococci",
"รักษา cervicitis: <b>ceftriaxone 500 mg IM ครั้งเดียว</b> + doxycycline 7 วัน ถ้ายังไม่ตัด chlamydia ออก",
"รักษาคู่นอนใน <b>60 วัน</b> และตรวจซ้ำที่ 3 เดือน; ทารกคลอดผ่านช่องคลอดเสี่ยง <b>ophthalmia neonatorum</b>"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตอบเหมือนกัน แต่ที่เขียนว่า GC \"มักพบเป็น PID: Fitz-Hugh–Curtis\" ชวนสับสน เพราะ <b>salpingitis ก็คือ PID</b> และ FHC เกิดจากทั้งสองเชื้อ · ช้อยอื่นแต่งเติม",
mnemonic="<b>\"GC ไต่ขึ้น: Cervix → Endometrium → Tube → Liver capsule\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Gonococcal Infections, PID; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 22 ปี ข้อมืออักเสบ เอ็นอักเสบ ตุ่มหนองที่นิ้ว หลังมีคู่นอนใหม่ → <b>disseminated gonococcal infection</b>",
"หญิง 31 ปี เคยเป็น PID 2 ครั้ง มีบุตรยาก HSG พบท่อตันส่วนปลาย → <b>hydrosalpinx/tubal factor</b>",
"ทารกอายุ 3 วัน ตาบวม หนองข้นมากสองข้าง → <b>gonococcal ophthalmia neonatorum</b>",
"หญิง 25 ปี gonococcal cervicitis ไม่ตั้งครรภ์ chlamydia ยังไม่ทราบผล → <b>ceftriaxone + doxycycline</b>"])
R(K,rec='ตัวพิมพ์: "6. Complication of neisseria gonorrhoeae infection" · ช้อยที่จดได้: 1. salpingitis · ไม่มีช้อยอื่น ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม · ตัวแดง: <b>"1. Salpingitis ตัวเด่นเป็น chlamydia มากกว่า" "ส่วน N. gonorrhea มักพบเป็น PID: fitz hugh curtis syndrome"</b> · หน้าตำราที่แปะ (โรคอักเสบติดเชื้อในอุ้งเชิงกราน): กลุ่มที่เกิดจาก Neisseria gonorrhoeae มักมีอาการมาก ปวดท้องน้อยทั้งสองข้าง หนองไหลตาม paracolic gutter ข้างขวาถึงตับเกิด perihepatitis; ไฮไลต์เหลืองที่ Neisseria gonorrhoeae, mucopurulent discharge, cervicitis คือปากมดลูกมีการอักเสบแดง, กดเจ็บที่มดลูกและปีกมดลูกร่วมด้วย เนื่องจากการอักเสบของท่อนำไข่ หรือมีหนองในท่อนำไข่ และ/หรือรังไข่; ไฮไลต์เขียวที่ Chlamydia trachomatis มักมีอาการน้อย ไม่มีไข้ อาจมีเลือดออกผิดปกติ ซึ่งมักเกิดจากการอักเสบของเยื่อบุมดลูก พบว่ามีท่อนำไข่อุดตัน หรือมีพังผืดในอุ้งเชิงกราน · ตารางที่ 10.2.1 เกณฑ์การวินิจฉัยโรคอุ้งเชิงกรานอักเสบทางคลินิก: CDC พ.ศ. 2558 (ขั้นต่ำ: โยกปากมดลูกเจ็บ กดเจ็บบริเวณมดลูก กดเจ็บด้านข้างของมดลูก; เพิ่มเติม: ไข้ &gt;38.3 องศา ระดูขาวผิดปกติหรือพบเม็ดเลือดขาวจำนวนมาก ESR สูง CRP สูง พบเชื้อ GC หรือ CT) เทียบกับ BASHH/European พ.ศ. 2555 · "แถม" สรุปแบบลายมือ: Leukorrhea (BV – Amsel\'s criteria, metronidazole 2 g oral single dose ไม่ต้อง treat partner; VVC – curd-like, budding yeast with pseudohyphae, clotrimazole/fluconazole/nystatin ไม่ต้อง treat partner; Trichomoniasis – strawberry cervix, green &amp; frothy, jerky movement, metronidazole 2 g ต้อง treat partner), PID (minimum/additional criteria, staging I–IV, ยาแต่ละ stage), STD (gonococcal urethritis – ceftriaxone 250 mg IM; non-gonococcal – azithromycin 1 g หรือ doxycycline 100 mg 1×2 7 วัน; herpes genitalis – acyclovir 400 mg 1×3 10 วัน; primary syphilis – hard chancre, painless, penicillin G 2.4 MU IM) บางบรรทัด [อ่านไม่ออก]')

K='SI133|Ro402|10'
F(K,
interp="หลังร่วมเพศ<b>ไม่ป้องกัน</b> มี<b>คันช่องคลอด + ตกขาวเหม็น</b> ไม่มี dysuria และ<b>ยาฆ่าเชื้อราไม่ได้ผล</b> → ถามโรค ให้หาโรคที่อธิบายได้ทั้งการติดทางเพศ อาการคัน และกลิ่นพร้อมกัน",
why="ใช้ 3 เบาะแสตัดทีละโรค: <b>antifungal ไม่หาย</b>ทำให้ candidiasis ลดลง · <b>กลิ่นเหม็น</b>เหลือ BV กับ trichomoniasis · <b>คัน + เพิ่งมีเพศสัมพันธ์ไม่ป้องกัน</b>เทไปที่ <b>Trichomonas vaginalis</b> ซึ่งเป็น STI และทำให้เยื่อบุอักเสบจริง ส่วน BV แทบไม่คัน · เชื้อเป็น protozoa จึงไม่ตอบสนองต่อ azole ที่ใช้กับเชื้อรา ต้องใช้ <b>nitroimidazole</b> · ระยะฟักตัวราว 5–28 วัน และไม่มี dysuria ก็เป็นได้ · ยืนยันด้วย wet mount หรือ NAAT",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ทำตัวแดงหนา <b>\"Trichomoniasis -&gt; เป็น STD\"</b>",
wrong={
"B":"Gonorrhea ติดที่ cervix และ urethra จึงมาด้วย<b>หนองและปัสสาวะแสบ</b> มากกว่าคันกับกลิ่นเหม็นจากช่องคลอด — จะถูกถ้าเป็นหญิง 23 ปี 5 วันหลังคู่นอนใหม่ <b>ปัสสาวะแสบ หนองเหลืองจาก os</b> และ NAAT พบเชื้อ",
"C":"Candidiasis คันมากแต่ตกขาวเป็นก้อน<b>ไม่มีกลิ่นเหม็น</b> ไม่ใช่ STI และควรดีขึ้นหลังได้ antifungal ที่ถูกขนาด — จะถูกถ้าเป็นหญิง 30 ปี คันหลังกิน antibiotic ตกขาวเหมือนนมบูด และ<b>หายหลัง clotrimazole</b>",
"D":"Chlamydia ส่วนใหญ่<b>ไม่มีอาการ</b> หรือมีเลือดหลังร่วมเพศกับ mucopurulent cervicitis ไม่ทำให้คันและเหม็น — จะถูกถ้าเป็นหญิง 20 ปี ไม่คัน ไม่มีกลิ่น แต่ <b>cervix เปราะเลือดออกง่าย</b> และ NAAT บวก",
"E":"BV เหม็นคาวและ antifungal ไม่ช่วยเหมือนกัน แต่<b>ไม่ค่อยคันและไม่อักเสบ</b> ตกขาวเทาบาง — จะถูกถ้าเป็นหญิง 27 ปี สวนล้างเป็นประจำ กลิ่นคาวหลังร่วมเพศ <b>ไม่คัน</b> และ clue cell จำนวนมาก"},
trap="<b>BV</b> เป็นคู่หลอกที่ใกล้ที่สุดเพราะเหม็นและไม่ตอบสนองต่อ antifungal เหมือนกัน — ใช้<b>อาการคัน</b>กับ<b>การสัมผัสทางเพศ</b>แยก แล้วตรวจ wet smear เพื่อยืนยัน อย่ารักษาตามอาการอย่างเดียว",
summary=[
"คัน + เหม็น + คู่นอนใหม่ + antifungal ไม่หาย = <b>trichomoniasis</b> จนกว่าจะตรวจกล้องแย้ง",
"คัน<b>ไม่เหม็น</b> → candidiasis; เหม็น<b>ไม่คัน</b> → BV; <b>คันและเหม็น</b> → trichomoniasis",
"ตกขาวทุกรายตรวจ <b>pH, whiff test, saline และ KOH</b> เพราะเดาจากอาการผิดบ่อย",
"รักษาหญิง <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> ได้ผลดีกว่า 2 g ครั้งเดียว",
"ต้อง<b>รักษาคู่นอน</b>แม้ไม่มีอาการ ชายส่วนใหญ่เป็นพาหะเงียบ และงดร่วมเพศจนหายทั้งคู่",
"สัมผัสเสี่ยง → ตรวจ <b>GC, CT, syphilis, HIV</b> และคุยเรื่องคุมกำเนิดฉุกเฉิน (ภายใน 5 วัน) กับ PEP (ภายใน 72 ชม.)",
"Trichomonas เพิ่มความเสี่ยง<b>ติดและแพร่ HIV</b> และสัมพันธ์กับคลอดก่อนกำหนด"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงคีย์รุ่นพี่และอธิบายอาการคันได้ดีกว่า BV · ที่ไม่เต็มเพราะไม่มีผล wet smear และ<b>รุ่นพี่ไม่ได้เขียนเหตุผลตัด BV</b> ไว้ ในคลินิกต้องส่องกล้องก่อน",
mnemonic="<b>\"คัน = รา · คาว = BV · ทั้งคันทั้งเหม็นหลังเพศสัมพันธ์ = Trich\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Trichomoniasis, Vulvovaginal Candidiasis; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 26 ปี ร่วมเพศไม่ป้องกันเมื่อ 40 ชม.ก่อน คู่นอนติด HIV ยังไม่รักษา → <b>เริ่ม HIV PEP 28 วัน</b>",
"หญิง 30 ปี คันซ้ำ 4 ครั้งใน 1 ปี KOH พบ hyphae ทุกครั้ง → <b>recurrent VVC</b>",
"หญิง 28 ปี trichomoniasis รักษา 7 วันครบ คู่นอนได้ยาแล้ว ยังพบเชื้อ → <b>metronidazole/tinidazole 2 g วันละครั้ง 7 วัน</b>",
"สามีของหญิงที่เป็น trichomoniasis ไม่มีอาการ → <b>metronidazole 2 g ครั้งเดียว</b>"])
R(K,rec='ตัวพิมพ์: "10. ไปมี sex ที่เกาะ something กลับมามีอาการคันช่องคลอด , ตกขาวกลิ่นเหม็น ไม่มีปัสสาวะแสบขัด ซื้อยา antifungal แล้วไม่หายเป็นโรคไร" · ช้อย: 1. Vulvovaginal candidiasis · 2. Trichomoniasis · 3. Bacterial vaginosis · 4. gonorrhea · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม โดยเน้นตัวแดงหนา "คันช่องคลอด , ตกขาวกลิ่นเหม็น" · 1. Vulvovaginal candidiasis -&gt; "เป็นเชื้อรา ควร treat ด้วย antifungal หาย" · <b>2. Trichomoniasis -&gt; เป็น STD (ตัวแดงหนา = คำตอบ)</b> · 3. Bacterial vaginosis (ไม่มีคำอธิบาย) · 4. Gonorrhea -&gt; "มักมีอาการปัสสาวะแสบขัดร่วมด้วย + ไม่คันช่องคลอด/ตกขาวกลิ่นเหม็น มักมาด้วย PID" · ตารางเทียบ 3 โรค: Bacterial Vaginosis (Gardnerella vaginalis, Mycoplasma hominis, other anaerobes; bad odor – gets worsen after intercourse; Gray-White/yellow; เสี่ยง self-douching, intrauterine device), Candidiasis (Candida albicans; itching, irritation, burning, dyspareunia, erythema; white curd-like; เสี่ยง corticosteroid, OCP, pregnant, DM, obese, CMI defect, broad spectrum ATB, persistent moisture), Trichomoniasis (discharge, bad odor, dyspareunia, dysuria, strawberry cervix; gray-green frothy; เสี่ยง sexual contacts, fomites) ไฮไลต์ส้มที่ปัจจัยเสี่ยงหลัก')

K='SI133|Ro402|11'
F(K,
interp="ภาพ speculum เห็น <b>cervix บวมแดง มีจุดเลือดออกเล็ก ๆ กระจายทั่ว</b> (strawberry cervix) ในหญิงที่ตกขาวผิดปกติ → ถามโรค เป็นข้ออ่านภาพที่ใช้ลักษณะจำเพาะ",
why="จุดแดงกระจายบน ectocervix และผนังช่องคลอดคือ <b>colpitis macularis</b> เกิดจาก <b>Trichomonas vaginalis</b> เกาะทำลาย squamous epithelium จนหลอดเลือดฝอยใต้ผิวขยายและเลือดออกเป็นจุด · ลักษณะนี้<b>จำเพาะสูงแต่ไวต่ำ</b> เห็นด้วยตาเปล่าราว 2% ของผู้ป่วย ไม่เห็นจึงตัดโรคไม่ได้ · จุดอยู่บน <b>squamous epithelium</b> ไม่ใช่หนองจาก os จึงเป็นการอักเสบของช่องคลอดมากกว่า endocervicitis",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่จดว่า <b>\"Cervix อาจมี strawberry cervix\"</b> และยืนยันด้วย wet smear",
wrong={
"A":"VVC ทำให้ผนังแดงได้ แต่ต้องเห็น<b>คราบขาวข้นเป็นก้อนเกาะผนัง</b> ไม่ใช่จุดเลือดออก — จะถูกถ้าเป็นหญิง 29 ปี ภาพ speculum เห็น<b>ก้อนขาวเหมือนนมบูด</b>เกาะ cervix และผนังช่องคลอดแดง",
"B":"Gonococcal cervicitis เด่นที่<b>หนองเหลืองไหลจาก os</b> และ endocervix เปราะ โดย ectocervix ไม่มีจุดแดงกระจาย — จะถูกถ้าเป็นหญิง 22 ปี ภาพเห็น<b>หนองข้นออกจาก external os</b> และ NAAT ยืนยัน",
"C":"Atrophic vaginitis เยื่อบุ<b>ซีด บาง เรียบ ไม่มี rugae</b> อาจมีจุดเลือดได้ แต่พื้นไม่แดงฉ่ำแบบในภาพ — จะถูกถ้าเป็นหญิง 65 ปี ช่องคลอดแห้งแคบ <b>เยื่อบุซีดบาง</b> แตะแล้วเลือดซึม",
"D":"BV <b>ไม่ทำให้เยื่อบุอักเสบ</b> cervix จึงดูปกติ มีเพียงตกขาวเทาบางเคลือบผนัง — จะถูกถ้าเป็นหญิง 26 ปี ภาพเห็นตกขาว<b>เทาเนื้อเดียวเคลือบผนังสีชมพูปกติ</b> และมีกลิ่นคาวปลา"},
trap="เห็น cervix แดงมีจุดแล้วตอบ <b>gonococcal cervicitis</b> เพราะคิดว่าทุกอย่างที่ cervix คือ cervicitis — ให้ดูตำแหน่ง: <b>จุดกระจายทั่ว ectocervix = Trichomonas</b>; หนองจาก os = GC/CT",
summary=[
"<b>Strawberry cervix = trichomoniasis</b> จำเพาะสูง แต่ไม่พบก็ยังเป็นโรคนี้ได้ จึงห้ามใช้ตัดโรคออก",
"Colposcopy หรือป้าย Lugol เห็นจุดไม่ติดสีแบบ<b>ลายเสือดาว</b> ชัดกว่าตาเปล่ามาก แต่ไม่ต้องทำเป็น routine",
"ตกขาวที่คู่กัน: <b>เหลืองเขียว เป็นฟอง เหม็น</b> pH &gt;4.5 และ WBC มาก",
"ยืนยัน: <b>wet mount เห็นเชื้อกระตุก</b>; ไม่พบให้ส่ง NAAT ซึ่งไวกว่า 95%",
"อ่านภาพ: <b>ก้อนขาว = Candida · เทาเคลือบ = BV · หนองจาก os = GC/CT · ซีดบาง = atrophy</b>",
"รักษา: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน + รักษาคู่นอน</b> และตรวจซ้ำใน 3 เดือน",
"การอักเสบทำให้ Pap smear อ่านเป็น <b>reactive change หรือ ASC-US</b> ได้ จึงควรรักษาก่อนตีความ"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ภาพในไฟล์แยก rotate เป็น strawberry cervix ชัดเจนและคีย์รุ่นพี่ตอบเหมือนกัน · หมายเหตุในไฟล์รวมว่า <b>ไม่มีภาพ</b> นั้นคลาดเคลื่อน เพราะภาพอยู่ในไฟล์ rotate",
mnemonic="<b>\"สตรอว์เบอร์รีมีจุด = Trich กระตุก\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Trichomoniasis; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"ภาพ cervix เห็นหนองเหลืองจาก os และเลือดออกเมื่อแตะ → <b>mucopurulent cervicitis ส่ง NAAT GC/CT</b>",
"ภาพช่องคลอดเห็นก้อนขาวเกาะผนัง หญิงตั้งครรภ์ → <b>topical azole 7 วัน</b>",
"หญิง 31 ปี strawberry cervix แต่ wet mount ลบ ทำอะไรต่อ → <b>ส่ง NAAT for T. vaginalis</b>",
"ภาพ cervix มีติ่งแดงเรียบยื่นจาก os → <b>cervical polyp ทำ polypectomy</b>"])
R(K,rec='รูป: ภาพ speculum เห็น cervix สีชมพูแดงมีจุดเลือดออกแดงเล็ก ๆ กระจายทั่ว (strawberry cervix) · ตัวพิมพ์: "11 ให้ภาพนี้มาเป็นโรคอะไร" · ช้อยที่จดได้: 1. trichomoniasis · ไม่มีลายมือหรือไฮไลต์',
key_='รูปเดียวกัน · ตัวพิมพ์: "11. ภาพนี้คือโรคอะไร" · <b>1. trichomoniasis</b> · ตัวแดง: "ผล PV ที่พบใน Trichomoniasis – Frothy, yellow-green, malodorous discharge – Vaginal mucosa erythematous, sometimes with petechiae – Cervix อาจมี strawberry cervix" · "ยืนยันด้วยการทำ Wet smear จะพบ Twitching/Jerky movement"')

K='SI133|Ro402|12'
F(K,
interp="ถามสิ่งที่<b>พบบ่อยที่สุดใน vulvovaginal candidiasis (VVC)</b> จากผลตรวจข้างเตียง → ต้องรู้ค่า pH, สัดส่วน PMN ต่อ epithelial cell และชนิดเซลล์ของแต่ละโรค",
why="Candida ทำให้<b>คันและแดงมากแต่ WBC ใน smear มักไม่เพิ่ม</b> สัดส่วน <b>PMN : epithelial cell จึง &lt;1</b> เหมือนคนปกติและ BV ส่วนโรคที่ PMN มาก (&gt;1) คือ trichomoniasis, cervicitis จาก GC/CT, aerobic vaginitis และ atrophic vaginitis · lactobacilli ยังอยู่จึงคง <b>pH ≤4.5</b> · ยืนยันด้วย <b>10% KOH</b> ซึ่งละลายเซลล์อื่นให้เห็น budding yeast กับ pseudohyphae ไวราว 50–70% ถ้าลบแต่อาการชัดให้เพาะเชื้อ",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ทำตัวแดงหนา <b>\"PMN : EC less than 1\"</b> พร้อมตารางเทียบ",
wrong={
"A":"Parabasal cell คือเซลล์ชั้นลึกที่หลุดออกมาเมื่อ<b>เยื่อบุไม่สุกเพราะ estrogen ต่ำ</b>หรืออักเสบรุนแรง — จะถูกถ้าเป็นผล wet smear ของ<b>หญิง 62 ปี ช่องคลอดแห้งแสบ</b> เยื่อบุซีดบาง ซึ่งเป็น atrophic vaginitis",
"C":"Clue cell คือ epithelial cell ที่<b>แบคทีเรียเกาะจนขอบเบลอ</b> เป็นเกณฑ์ของ BV ไม่ใช่เชื้อรา — จะถูกถ้าเป็นผลตรวจของ<b>หญิง 28 ปี ตกขาวเทาบางเหม็นคาว</b> whiff บวก ไม่คัน",
"D":"VVC เกิดในช่องคลอดที่<b>เป็นกรดปกติ (pH ≤4.5)</b> ค่าที่สูงให้คิดถึงโรคอื่นหรือติดเชื้อร่วม — จะถูกถ้าเป็นผลตรวจของ<b>หญิง 30 ปี ตกขาวเหลืองเขียวเป็นฟอง</b> ซึ่งเป็น trichomoniasis",
"E":"Cervical erosion หรือ cervix เปราะแดงเกี่ยวกับ <b>cervicitis และ ectropion</b> VVC อยู่ที่ vulva กับผนังช่องคลอด — จะถูกถ้าเป็นลักษณะที่พบใน<b>หญิง 21 ปี chlamydial cervicitis</b> เลือดออกหลังร่วมเพศ"},
trap="VVC คันแดงมากจึงคิดว่า <b>WBC ต้องเยอะ</b> และตัดช้อย B ทิ้ง — จำว่า VVC เป็นข้อยกเว้น: <b>อาการมาก WBC น้อย pH ปกติ</b> ถ้า PMN มากต้องหาการติดเชื้อร่วม โดยเฉพาะ trichomonas หรือ GC/CT",
summary=[
"VVC: <b>pH ≤4.5, PMN:EC &lt;1</b>, KOH พบ budding yeast/pseudohyphae, whiff ลบ",
"<b>PMN:EC &lt;1</b>: ปกติ, VVC, BV; <b>PMN:EC &gt;1</b>: trichomoniasis, GC/CT cervicitis, aerobic และ atrophic vaginitis",
"อาการ: คัน แสบ ตกขาว<b>ขาวข้นเหมือนนมบูด</b> เจ็บเวลาร่วมเพศ แสบเมื่อปัสสาวะโดนผิว",
"ปัจจัยเสี่ยง: <b>antibiotic, เบาหวาน, ตั้งครรภ์, steroid, ภูมิคุ้มกันต่ำ</b>",
"Uncomplicated: <b>topical azole 1–7 วัน หรือ fluconazole 150 mg ครั้งเดียว</b>",
"Severe: <b>fluconazole 150 mg 2–3 ครั้ง ห่างกัน 72 ชม.</b>; ตั้งครรภ์: topical azole 7 วันเท่านั้น",
"Recurrent VVC = <b>≥3 ครั้งใน 1 ปี</b> → เพาะเชื้อ แล้วให้ fluconazole สัปดาห์ละครั้ง 6 เดือน"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และตารางเทียบที่ใส่ PMN:EC &lt;1 ในช่อง candidiasis · ข้อจำกัดคือค่านี้<b>ไม่จำเพาะ</b> เพราะคนปกติและ BV ก็ &lt;1 สิ่งที่ยืนยันโรคจริงคือ hyphae ซึ่งไม่มีในช้อย",
mnemonic="<b>\"รา: กรดเดิม เม็ดขาวน้อย คันมาก\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Vulvovaginal Candidiasis; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 33 ปี คัน pH 4.0 KOH ลบ แต่ตกขาวเป็นก้อนชัด ตรวจอะไรต่อ → <b>เพาะเชื้อรา</b>",
"หญิงครรภ์ 10 สัปดาห์ VVC มีอาการ → <b>clotrimazole ทาช่องคลอด 7 วัน</b>",
"หญิง 40 ปี VVC ดื้อ fluconazole เพาะได้ C. glabrata → <b>boric acid 600 mg ทางช่องคลอด</b>",
"หญิงคันมาก pH 4.0 PMN มาก lactobacilli มากผิดปกติ cytolysis → <b>cytolytic vaginitis</b>"])
R(K,rec='ตัวพิมพ์: "12. อันไหน most common in vvc" · ช้อย: 1. PMN : EC less than 1 · 2. pH more than 4.5 · 3. Cervical erosion · 4. Parabasal cell in wet smear · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "12. อันไหน most common in vvc (Vulvovaginal candidiasis)" · <b>1. PMN : EC less than 1 (ตัวแดงหนา = คำตอบ)</b> · ช้อย 2–4 เดิม · ตัวแดง: "เฉลยช้อย 1 ตามรูป" · "ช้อย 3 มักพบใน cervicitis (เช่น จาก Chlamydia trachomatis, Neisseria gonorrhoeae)" · "ช้อย 4 มักพบใน atrophic vaginitis (ex menopause, hypoestrogenism)" · ตารางเทียบ ปกติ / Candidiasis / Cytolytic vaginitis / Bacterial vaginosis / Aerobic vaginitis / Gonorrhea / Non-gonococcal infection / Trichomoniasis: pH ≤4.5 ใน 3 ช่องแรก และ &gt;4.5 ในช่องที่เหลือ · PMN:EC &lt;1 ในปกติ, Candidiasis*, BV และ &gt;1 ใน Cytolytic*, Aerobic, Gonorrhea, Non-gonococcal, Trichomoniasis · Gram stain: Lactobacilli (gram+ rod) / pseudohyphae, budding yeast / Lactobacilli (gram+ rod) / clue cells / Various organisms / Gram-negative diplococci / - / Trichomonad · อาการ candidiasis: คัน แสบ แผลถลอก ก้อนคล้ายนมบูด เจ็บเวลามีเพศสัมพันธ์')

K='SI133|Ro402|14'
F(K,
interp="ถามว่าข้อใด<b>ไม่ใช่การตรวจข้างเตียง</b>สำหรับ BV → เทียบกับเกณฑ์ Amsel ซึ่งทำได้ทันทีใน OPD แล้วหาข้อที่ต้อง<b>ย้อมสีและส่งห้องปฏิบัติการ</b>",
why="การวินิจฉัย BV มี 2 ระบบ · <b>Amsel (ข้างเตียง ≥3 ใน 4)</b>: ดูตกขาวเทาบางเนื้อเดียว วัด pH &gt;4.5 หยด 10% KOH แล้วได้กลิ่นคาว (whiff) และส่อง saline wet mount หา clue cell &gt;20% · <b>Nugent (ห้องแล็บ)</b>: ย้อม Gram แล้วให้คะแนนจำนวน <b>Lactobacillus</b> ที่ลดลง, Gardnerella/Bacteroides และ curved rod รวม 0–10 โดย 7–10 = BV การประเมิน lactobacilli จึงต้อง<b>ย้อมสีและมีผู้อ่านที่ชำนาญ</b> ไม่ใช่งานข้างเตียง",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่จดว่า <b>\"ต้องใช้ Gram stain -&gt; ไม่ใช่ bedside investigation\"</b>",
wrong={
"A":"ข้อความถูก: whiff test เป็น<b>การตรวจข้างเตียง</b> หยด 10% KOH บนตกขาวแล้วดมกลิ่นทันที ด่างทำให้ amine ระเหยเป็นกลิ่นคาวปลา เป็น 1 ใน 4 ข้อของ Amsel แต่ trichomoniasis ก็บวกได้",
"B":"ข้อความถูก: vaginal pH วัดได้<b>ทันทีด้วยแถบกระดาษ</b> ป้ายจากผนังช่องคลอดด้านข้าง ค่า &gt;4.5 เข้าเกณฑ์ Amsel ไวแต่ไม่จำเพาะ เพราะเลือด น้ำอสุจิ และมูกปากมดลูกทำให้สูงได้",
"D":"ข้อความถูก: wet smear หยด <b>saline แล้วส่องกล้องใน OPD</b> ได้เลย เห็น clue cell &gt;20% ของ epithelial cell ซึ่งเป็นข้อที่<b>จำเพาะที่สุด</b>ของ Amsel และดู trichomonads กับ WBC ได้พร้อมกัน",
"E":"ข้อความถูก: การดูตกขาวผ่าน speculum ทำได้ทันที ลักษณะ<b>เทาหรือขาวบาง เนื้อเดียว เคลือบผนังเรียบ</b> เป็นข้อแรกของ Amsel และต่างจากก้อนขาวของ candidiasis"},
trap="รู้ว่า BV คือ <b>lactobacilli ลดลง</b> จึงคิดว่าเป็นเกณฑ์วินิจฉัยและมองข้ามคำว่า <b>NOT bedside</b> — ถามตัวเองว่าทำเสร็จในห้องตรวจได้ไหม: ดู วัด pH ดม ส่องสด = ได้; <b>ย้อม Gram นับเชื้อ = ส่งแล็บ</b>",
summary=[
"Amsel 4 ข้อเป็น <b>bedside ทั้งหมด</b>: ลักษณะตกขาว, pH &gt;4.5, whiff, clue cell &gt;20%",
"Nugent score จาก Gram stain: <b>0–3 ปกติ · 4–6 intermediate · 7–10 BV</b> ใช้เป็นมาตรฐานอ้างอิง",
"Nugent ดู 3 morphotype: <b>Lactobacillus, Gardnerella/Bacteroides, Mobiluncus</b>",
"<b>เพาะเชื้อ Gardnerella ไม่ช่วย</b>เพราะพบในหญิงปกติได้ และ Pap smear ไวต่ำสำหรับ BV",
"BV NAAT ใช้ได้ในหญิง<b>ที่มีอาการ</b>เท่านั้น เพราะบอกสัดส่วนของ lactobacilli กับ anaerobe",
"Lactobacilli สร้าง <b>lactic acid และ H₂O₂</b> คุม pH 3.8–4.5; ลดลงจาก antibiotic และการสวนล้าง",
"รักษาเมื่อมีอาการด้วย <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> หรือยาทางช่องคลอด"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และหลัก Amsel เทียบ Nugent · ช้อยสั้นเกินไป (แค่คำว่า <b>Lactobacilli</b>) ต้องตีความว่าเป็นการนับเชื้อจาก Gram stain เพราะใน wet smear ก็เห็น lactobacilli คร่าว ๆ ได้",
mnemonic="<b>\"ดู–วัด–ดม–ส่อง = Amsel ข้างเตียง · ย้อม–นับ = Nugent ในแล็บ\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Bacterial Vaginosis; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 25 ปี ตกขาวเทาบาง pH 5 whiff ลบ clue cell 30% → <b>BV เพราะครบ Amsel 3 ข้อ</b>",
"งานวิจัยต้องการมาตรฐานอ้างอิงวินิจฉัย BV ใช้อะไร → <b>Nugent score จาก Gram stain</b>",
"หญิงกำลังมีระดู วัด pH ช่องคลอดได้ 6 → <b>แปลผลไม่ได้ เลือดทำให้ pH สูง</b>",
"หญิง 30 ปี ไม่มีอาการ เพาะเชื้อช่องคลอดขึ้น Gardnerella vaginalis → <b>ไม่ต้องรักษา</b>"])
R(K,rec='ตัวพิมพ์: "14 What is not bed side investigation for bacterial vaginosis" · ช้อย: 1. Whiff test · 2. pH · 3. Ladctobacillii · 4. Wet smear · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "14. What is not bedside investigation for bacterial vaginosis" · 1. Whiff test · 2. pH · <b>3. Lactobacilli (ตัวแดงหนา = คำตอบ)</b> · 4. Wet smear · ตัวแดง: "เฉลยช้อย 3" · 1. "ใช้ 10% KOH หยดบน vaginal discharge (BV ควร positive : กลิ่นคาวปลาแรงขึ้น)" · 2. "วัด vaginal fluid pH (BV มัก &gt;4.5)" · 3. "ต้องใช้ Gram stain -&gt; ไม่ใช่ bedside investigation" · 4. "Saline wet mount เพื่อดู clue cells"')

K='SI133|Ro402|16'
F(K,
interp="หญิงที่เป็น <b>PID ซ้ำจาก N. gonorrhoeae</b> แล้ว<b>ปวดใต้ชายโครงขวา</b> → ถามการวินิจฉัย ต้องเชื่อมการติดเชื้อในเชิงกรานกับอาการบริเวณตับ",
why="Fitz-Hugh–Curtis syndrome คือ <b>perihepatitis</b> ที่เกิดร่วมกับ PID เชื้อจากท่อนำไข่ไหลขึ้นตาม <b>right paracolic gutter</b> ไปอักเสบที่ผิวตับ (Glisson capsule) กับ peritoneum จึงปวด RUQ แปลบเวลาหายใจลึกหรือขยับ อาจร้าวไหล่ขวา · เนื้อตับไม่อักเสบ <b>LFT จึงปกติหรือสูงเล็กน้อย</b> และถุงน้ำดีปกติใน ultrasound · ระยะเรื้อรังเห็น <b>\"violin-string\" adhesion</b> ระหว่างตับกับผนังหน้าท้อง · รักษาด้วยยาสูตรเดียวกับ PID",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ตอบ <b>\"Fitz hugh curtis\"</b> พร้อมภาพพังผืดเหนือตับ",
wrong={
"B":"Viral hepatitis ปวดตื้อใต้ชายโครงขวาร่วมกับ<b>อ่อนเพลีย เหลือง และ ALT สูงหลายร้อยถึงพัน</b> ไม่เกี่ยวกับ PID — จะถูกถ้าเป็นหญิง 28 ปี ปัสสาวะเข้ม ตาเหลือง <b>ALT 1,500 U/L และ HBsAg บวก</b>",
"C":"Pelvic adhesion เป็นผลของ PID ซ้ำจริง แต่ทำให้<b>ปวดเชิงกรานเรื้อรัง</b> เจ็บลึกเวลาร่วมเพศ และมีบุตรยาก ไม่ใช่ RUQ — จะถูกถ้าเป็นหญิง 34 ปี เคย PID หลายครั้ง <b>ปวดท้องน้อย 1 ปี</b> มดลูกไม่เคลื่อน",
"D":"Gallstone ที่มีอาการให้ <b>biliary colic หลังอาหารมัน</b> ปวดเป็นพัก ๆ แล้วหาย ไม่สัมพันธ์กับการติดเชื้อในเชิงกราน — จะถูกถ้าเป็นหญิง 42 ปี BMI 32 ปวด RUQ หลังกินของทอด และ <b>ultrasound พบนิ่ว</b>",
"E":"Acute cholecystitis มีไข้และปวด RUQ เหมือนกัน แต่ต้องมี <b>Murphy sign</b> กับถุงน้ำดีหนาในภาพ — จะถูกถ้าเป็นหญิง 45 ปี ปวด RUQ ต่อเนื่อง 8 ชม. Murphy บวก <b>ผนังถุงน้ำดีหนา 6 mm และมีนิ่ว</b>"},
trap="ปวด RUQ แล้วพุ่งไปที่<b>ถุงน้ำดี</b>จนลืมประวัติ — ในหญิงวัยเจริญพันธุ์ให้ถามถึง<b>ตกขาว ปวดท้องน้อย และ CMT</b> เสมอ ถ้ามี PID ร่วมกับ LFT และ ultrasound ถุงน้ำดีปกติ ให้คิดถึง FHC",
summary=[
"FHC = <b>PID + perihepatitis</b> พบราว 4–14% ของหญิงที่เป็น PID (บางรายงานสูงกว่า)",
"เชื้อ: <b>Chlamydia trachomatis และ N. gonorrhoeae</b> ปัจจุบัน chlamydia พบมากกว่า",
"ปวด RUQ แบบ <b>pleuritic</b> ร้าวไหล่ขวา อาจเด่นกว่าอาการท้องน้อยจนวินิจฉัยผิดเป็นโรคถุงน้ำดี",
"<b>LFT มักปกติ</b>หรือสูงเล็กน้อย; CT ระยะ arterial อาจเห็น hepatic capsule enhancement",
"Laparoscopy: ระยะแรกเป็นคราบหนอง ระยะหลังเป็น <b>violin-string adhesion</b>",
"รักษาเหมือน PID: <b>ceftriaxone + doxycycline + metronidazole รวม 14 วัน</b> + รักษาคู่นอน",
"ปวดเรื้อรังหลังหายติดเชื้อ → พิจารณา <b>laparoscopic adhesiolysis</b> หลังตัดสาเหตุอื่นแล้ว"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่จดว่า <b>เหมือนข้อสอบเก่า</b> และประวัติ PID ซ้ำชี้ชัด · ไฟล์จดไว้แค่คำตอบ ช้อยอื่นแต่งเติม ในคลินิกยังต้องตรวจ hCG, LFT และ ultrasound เพื่อตัดโรคตับและถุงน้ำดี",
mnemonic="<b>\"Fitz-Hugh–Curtis: หนองจากท่อ ขึ้นไปขึงสายไวโอลินที่ตับ\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Pelvic Inflammatory Disease; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 24 ปี PID ปวด RUQ ตอนหายใจเข้า LFT ปกติ รักษาอย่างไร → <b>ยาสูตรเดียวกับ PID</b>",
"หญิง 33 ปี ส่องกล้องเพราะมีบุตรยาก พบพังผืดเป็นเส้นระหว่างตับกับผนังหน้าท้อง → <b>เคยเป็น FHC</b>",
"หญิง 30 ปี PID ไข้ไม่ลดหลังยา IV 72 ชม. คลำก้อนข้างมดลูก → <b>TOA ทำ ultrasound/CT</b>",
"เส้นทางที่หนองจากเชิงกรานขึ้นถึงตับ → <b>right paracolic gutter</b>"])
R(K,rec='ตัวพิมพ์: "16 RUQ pain recurrent pid N.gonorrhae" · ช้อยที่จดได้: 1.Fitz hugh curtis · ไม่มีช้อยอื่น ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: "16. RUQ pain recurrent pid N.gonorrhae" · <b>1.Fitz hugh curtis - เหมือนข้อสอบเก่า (ตัวแดง = คำตอบ)</b> · ภาพ laparoscopy: พังผืดเป็นเส้นขึงระหว่างผิวตับกับผนังหน้าท้อง/กะบังลม มีคำกำกับ "เนื้อตับ"')

K='SI133|Ro403|12'
F(K,
interp="ปวดท้องน้อยรุนแรง <b>มีไข้</b> คลื่นไส้อาเจียน กดเจ็บ<b>มดลูก + adnexa ขวา + CMT</b> → ถามการวินิจฉัย ให้นับเกณฑ์ PID แล้วแยกจากสาเหตุ acute abdomen อื่น",
why="CDC ให้วินิจฉัย PID ทางคลินิกได้เมื่อหญิงกลุ่มเสี่ยงปวดท้องน้อยและมี <b>minimum criteria ≥1 ข้อ</b> (cervical motion, uterine หรือ adnexal tenderness) รายนี้มี<b>ครบ 3 ข้อ + ไข้</b> · uterine tenderness บอกว่า endometrium อักเสบด้วย จึงเป็นการติดเชื้อลามขึ้น ไม่ใช่โรคของอวัยวะเดียวข้างขวา · อาการรุนแรงและอาเจียนเป็น<b>ข้อบ่งชี้นอน รพ. ให้ยา IV</b> พร้อมตรวจ hCG และ ultrasound หา TOA กับไส้ติ่งอักเสบ",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่สรุปว่าพบ <b>\"minimum criteria ครบทั้ง 3 ข้อ\"</b> จึงวินิจฉัย PID",
wrong={
"A":"Ectopic pregnancy ทำให้เจ็บ adnexa และ CMT ได้ แต่<b>มักไม่มีไข้</b> และต้องมีประวัติขาดระดู — จะถูกถ้าเป็นหญิง 29 ปี ขาดระดู 6 สัปดาห์ เลือดออกกะปริบกะปรอย <b>hCG บวก</b> โพรงมดลูกว่าง",
"B":"Ovarian torsion ปวด<b>เฉียบพลันข้างเดียวเป็นพัก ๆ</b> พร้อมอาเจียน แต่ระยะแรกไม่มีไข้และไม่เจ็บมดลูก — จะถูกถ้าเป็นหญิง 24 ปี ปวดทันทีหลังออกกำลังกาย มี<b>ก้อนรังไข่ 7 cm</b> และ whirlpool sign",
"C":"Appendicitis มีไข้ อาเจียน และปวดขวาได้ แต่<b>ไม่ทำให้มดลูกกดเจ็บ</b> และจุดเจ็บสูงกว่าที่ McBurney — จะถูกถ้าเป็นหญิง 20 ปี ปวดรอบสะดือ<b>ย้ายมา RLQ</b> เบื่ออาหาร และ CT พบไส้ติ่ง 10 mm",
"E":"Ruptured corpus luteum ปวดทันทีช่วง <b>luteal phase</b> มักหลังร่วมเพศ มีเลือดในช่องท้องแต่ไม่ค่อยมีไข้ — จะถูกถ้าเป็นหญิง 27 ปี วันที่ 23 ของรอบ ปวดหลังร่วมเพศ hCG ลบ และ <b>free fluid ใน cul-de-sac</b>"},
trap="เจ็บ<b>ข้างขวา + ไข้ + อาเจียน</b>ชวนให้ตอบ appendicitis — ให้ดูการตรวจภายใน: <b>CMT ร่วมกับ uterine tenderness</b> ชี้ PID ส่วน CMT เดี่ยว ๆ พบในไส้ติ่งอักเสบแบบ pelvic ได้ จึงควรถ่ายภาพเมื่อไม่ชัด",
summary=[
"PID: ปวดท้องน้อย + <b>CMT หรือ uterine หรือ adnexal tenderness ≥1 ข้อ</b> → เริ่มยาได้เลย",
"เกณฑ์เสริมเพิ่มความจำเพาะ: <b>ไข้ &gt;38.3 °C</b>, ตกขาวเป็นหนอง, WBC มาก, ESR/CRP สูง, พบ GC/CT",
"เกณฑ์จำเพาะที่สุด: endometrial biopsy พบ endometritis, <b>ท่อหนามีน้ำ/TOA</b> ในภาพ หรือ laparoscopy",
"ทุกราย <b>hCG ก่อน</b> เพื่อตัด ectopic pregnancy แล้วส่ง NAAT GC/CT, HIV และ syphilis",
"นอน รพ.: <b>อาเจียน ไข้ &gt;38.5 °C</b> ตั้งครรภ์ TOA แยกโรคผ่าตัดไม่ได้ หรือยากินไม่ได้ผล",
"IV: <b>ceftriaxone 1 g ทุก 24 ชม. + doxycycline + metronidazole</b> แล้วเปลี่ยนเป็นกินจนครบ 14 วัน",
"ดีขึ้นภายใน <b>72 ชม.</b>; ถ้าไม่ดีให้หา TOA หรือทบทวนวินิจฉัย"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ช้อยที่จดได้ 3 ข้อไม่มี PID แต่คีย์รุ่นพี่วิเคราะห์ว่าเข้าเกณฑ์ PID จึง<b>เติมช้อยนี้</b> · CDC ใช้ minimum criteria เพียง 1 ข้อ ไม่ต้องมี additional ร่วมเหมือนที่รุ่นพี่จด",
mnemonic="<b>\"โยกเจ็บ มดลูกเจ็บ ปีกเจ็บ — ข้อเดียวก็เริ่มยา PID\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Pelvic Inflammatory Disease; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 23 ปี ปวดท้องน้อย uterine tenderness ข้อเดียว ไม่มีไข้ hCG ลบ → <b>เริ่มยารักษา PID</b>",
"หญิง 28 ปี TOA 8 cm ได้ยา IV 72 ชม. ไข้ยังสูง → <b>ระบายหนองผ่าน image guidance หรือผ่าตัด</b>",
"หญิง 35 ปี PID ช็อก ท้องแข็งทั้งท้อง ก้อนข้างมดลูกยุบ → <b>ruptured TOA ผ่าตัดด่วน</b>",
"หญิงใส่ IUD เป็น PID ไม่รุนแรง → <b>ให้ยาโดยไม่ต้องถอด IUD</b> แล้วประเมินใน 48–72 ชม."])
R(K,rec='ตัวพิมพ์: "12. ผู้หญิงปวดท้องน้อยมาก มีไข้ uterus&amp;adnexa tenderness ฝั่งขวา มี cervical motion tenderness มีคลื่นไส้อาเจียน ถามว่าเป็นอะไร" · ช้อย: 1. Appendicitis · 2. Ectopic preg · 3. Rupture corpus luteum · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม ไฮไลต์เหลืองที่ ปวดท้องน้อยมาก, มีไข้, uterus&amp;adnexa tenderness, มี cervical motion tenderness, คลื่นไส้อาเจียน · ช้อยเดิม 3 ข้อ (ไม่ได้เลือกข้อใด) · ตัวแดง: "อ้างอิงตาม criteria ของ <b>Pelvic inflammatory disease (PID)</b> (ไฮไลต์) คือการมี 1 minimum criteria และ 1 additional criteria สามารถวินิจฉัยโรคได้" · "พบ minimum criteria ครบทั้ง 3 ข้อ ได้แก่ cervical motion tenderness, uterine tenderness และ adnexal tenderness และพบ additional criteria 1 ข้อ คือ fever (อนุมานว่า &gt;38.3 °C) จึงสามารถวินิจฉัย PID ได้" · "1) Appendicitis : ผู้ป่วยมีไข้ได้ แต่ไม่ควรมี cervical motion tenderness และ uterus/adnexa tenderness 2) Ectopic pregnancy : สามารถมี cervical motion tenderness และ adnexa tenderness ได้ แต่ไม่ค่อยเกิด uterus tenderness 3) Ruptured corpus luteum cyst : ผู้ป่วยมีไข้ได้ สามารถมี adnexa tenderness ได้ แต่ไม่ค่อยเกิด cervical motion tenderness และ uterus tenderness" · ตาราง Criteria for PID : 1 minimum + 1 additional (minimum 3 ข้อ · additional: fever &gt;38.3 °C, abnormal mucopurulent discharge, abundant WBCs on vaginal saline microscopy, elevated ESR/CRP, evidence of gonococcal or C. trachomatis infection · most specific: endometrial biopsy, thickened tubes/hydrosalpinx/tubo-ovarian complex หรือ tubal hyperemia จาก transvaginal sonography/MRI)')
save('A8_2')
