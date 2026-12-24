import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro408|21',
interp="หญิง<b>คัน vulva รุนแรงโดยไม่มีตกขาว</b> มีเพศสัมพันธ์ล่าสุด 5 วันก่อน → ถามการวินิจฉัยที่เป็นไปได้มากที่สุด โดยใช้<b>อาการเด่นคือคัน</b> ไม่ใช่ประวัติเพศสัมพันธ์",
why="<i>Candida</i> เกาะ vulva และช่องคลอดแล้วเปลี่ยนเป็น hyphae หลั่ง <b>candidalysin</b> กระตุ้นให้เยื่อบุอักเสบ จึง<b>คันและแสบเด่น</b>กว่าปริมาณตกขาว หลายรายมีตกขาวน้อยจนไม่สังเกต และ vulva แดงมีรอยเกา ประวัติ 5 วันเป็นตัวลวงให้คิดถึงระยะฟักของ GC (ราว 2–14 วัน) แต่ GC และ chlamydia ติดที่ endocervix ซึ่ง<b>ไม่ทำให้คัน</b> ส่วน BV กับ TV นำด้วยตกขาว",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ทำตัวแดง VVC และเขียนว่า <b>\"มันดูเป็นอาการเด่นคัน\"</b>",
wrong={
"A":"Gonorrhea ในหญิงมัก<b>ไม่มีอาการ</b> ถ้ามีจะเป็นตกขาวหนองหรือ dysuria ใน 2–14 วัน ไม่ใช่คัน เวลา 5 วันจึงเข้าได้แต่ลักษณะไม่เข้า — จะถูกถ้าเป็นหญิง 21 ปี <b>หนองจาก cervix</b> และปัสสาวะแสบ 5 วันหลังมีคู่ใหม่",
"B":"BV เด่นที่<b>ตกขาวเทาเหม็นคาว</b> และไม่ค่อยคันเพราะไม่มีการอักเสบ การไม่มีตกขาวจึงขัดกับโรคนี้โดยตรง — จะถูกถ้าเป็นหญิง 29 ปี ไม่คัน แต่<b>เหม็นคาวหลังร่วมเพศ</b> pH 5 และ whiff บวก",
"D":"Trichomoniasis คันได้มาก แต่มักมี<b>ตกขาวมากเหลืองเขียวเป็นฟอง</b>ให้เห็น — จะถูกถ้าเป็นหญิง 25 ปี คันร่วมกับตกขาวเป็นฟอง pH 6 และ <b>wet smear พบตัวว่ายกระตุก</b>",
"E":"Chlamydia ส่วนใหญ่<b>ไม่มีอาการ</b> ถ้ามีจะเป็นเลือดออกหลังร่วมเพศหรือตกขาวมูกหนอง และแสดงหลังติดเชื้อ 1–3 สัปดาห์ — จะถูกถ้าเป็นหญิง 19 ปี <b>postcoital bleeding</b> cervix เปื่อยง่าย และ NAAT บวก"},
trap="เห็น<b>เพศสัมพันธ์ 5 วันก่อน + ไม่มีตกขาว</b>แล้วตอบ GC หรือ chlamydia เพราะ \"STI มักไม่มีอาการ\" — แต่โจทย์บอกชัดว่า<b>มีอาการคือคันมาก</b> โรคที่คันเด่นที่สุดคือ candidiasis",
summary=[
"<b>คันเด่น</b> = candidiasis ก่อนเสมอ ตกขาวอาจน้อยหรือไม่มีเลย",
"ตรวจพบ vulva แดงบวม <b>รอยเกา รอยแตก</b> satellite lesion และ pH ≤4.5",
"ยืนยันด้วย <b>KOH หรือ wet smear</b> ถ้าลบแต่ยังสงสัยให้ส่ง culture ก่อนรักษาซ้ำ",
"รักษา: <b>fluconazole 150 mg ครั้งเดียว</b> หรือ clotrimazole สอดช่องคลอด · รุนแรงให้ fluconazole 2 ครั้งห่างกัน 72 ชม. หรือยาทา 7–14 วัน",
"คัน vulva ไม่มีตกขาวและยาราไม่ได้ผล: <b>contact dermatitis, lichen sclerosus, หิด โลน</b>",
"ผู้สูงอายุคันเรื้อรังหรือมีแผลหนาขาว → <b>vulvar biopsy</b> เพื่อตัด VIN/มะเร็ง",
"ระยะฟัก: GC <b>2–14 วัน</b> · chlamydia 1–3 สัปดาห์ · trichomonas ราว 5–28 วัน จึงใช้เวลาอย่างเดียวแยกโรคไม่ได้"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่ตอบ VVC แม้จดว่า <b>AI 2 ตัวตอบไม่เหมือนกัน</b> (อีกตัวเลือก GC/chlamydia เพราะมักไม่มีอาการ) แต่เหตุผลนั้นใช้ไม่ได้กับคนที่คันมาก ในผู้ป่วยจริงยังต้องแยกโรคผิวหนัง",
mnemonic="<b>\"คันนำ = Candida · กลิ่นนำ = BV · ฟองนำ = Trich\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); CDC STI Treatment Guidelines 2021 — Vulvovaginal candidiasis; Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง 65 ปี คัน vulva เรื้อรัง ผิวขาวบางย่นคล้ายกระดาษ labia minora ยุบ → <b>lichen sclerosus</b>",
"หญิงคันมากตอนกลางคืน คนในบ้านคันด้วย มีตุ่มง่ามนิ้ว → <b>scabies</b>",
"หญิงคัน vulva หลังเปลี่ยนแผ่นอนามัย KOH ลบ → <b>contact dermatitis หยุดสิ่งกระตุ้น</b>",
"หญิง VVC vulva บวมแตกมาก → <b>fluconazole 150 mg 2 ครั้งห่างกัน 72 ชั่วโมง</b>"])
R('SI133|Ro408|21',
rec='ตัวพิมพ์: "21. คันยิกๆ no discharge มีเพศสัมพันธ์ล่าสุด 5 วันก่อน" · ช้อย: 1. VVC · 2. BV · 3. TV · 4. Gonnorrhea · 5. Chlamydia · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน · <b>1. VVC</b> (ตัวแดง = คำตอบ) ต่อด้วยตัวส้ม "ข้อนี้ AI 2ตัวตอบไม่เหมือนกัน 555 ส่วนตัวตอบอันนี้ละกัน มันดูเป็นอาการเด่นคัน" · 2. BV · 3. TV · 4. Gonnorrhea · 5. Chlamydia · ตัวแดง: "ไปดูอาการแต่ละอัน และ riskfactor + Tx เพิ่มเติม" · ภาพหน้าจอ AI ตัวแรก (อังกฤษ): VVC, BV, TV มักมาด้วยตกขาว · Gonorrhea และ Chlamydia มักไม่มีอาการในหญิง ระยะฟัก GC 2-14 วัน chlamydia 1-3 สัปดาห์ สรุปว่า "The most likely candidates are 4 (Gonorrhea) and 5 (Chlamydia)" · ภาพหน้าจอ AI ตัวที่สอง (ไทย): 1. VVC อาการหลักคันมาก ถ้า "คันยิกๆ ไม่มีตกขาว" → เป็นไปได้ (บางรายคันนำก่อนตกขาวออก) ✅ สอดคล้องมากที่สุด · 2. BV ❌ มักไม่คัน · 3. TV ❌ "no discharge" ไม่น่าจะใช่ · 4. Gonorrhea ❌ ไม่มีตกขาว · 5. Chlamydia ❌ ไม่คัน · ตารางที่แปะ "2022 Thai Guideline — Table 1. Characteristics of vaginal discharge by various conditions": Normal pH ≤4.5 · Candidiasis itching, stinging, abrasion, thick curd-like discharge, dyspareunia pH ≤4.5 · Cytolytic vaginitis pH ≤4.5 · BV no inflammation, fishy-odored homogeneous whitish discharge pH &gt;4.5 clue cells · Aerobic vaginitis &gt;4.5 · Gonorrhea &gt;4.5 gram negative diplococci · Non-gonococcal &gt;4.5 · Trichomoniasis itching, large amount, yellow or green discharge &gt;4.5 (กรอบแดงที่คอลัมน์ Gonorrhea และ Non-gonococcal) · ลายมือเหนือตาราง: "dysbiosis" โยงไป "Candidiasis" และ "bacterial vaginosis" (คำใต้ dysbiosis [อ่านไม่ออก])')

F('SI133|Ro408|22',
interp="อาการให้เป็นคะแนน: <b>คัน 3+</b> ตกขาว 2+ แผลถลอก 1+ แสบขัด 1+ เจ็บเวลาร่วมเพศ 1+ และ<b>ไม่มีกลิ่น</b> → ถามการวินิจฉัย ให้หาโรคที่คันเด่นที่สุดและไม่มีกลิ่น",
why="ชุดอาการนี้คือภาพของ <b>vulvovaginal candidiasis</b> เชื้อทำให้เยื่อบุและผิวหนัง vulva อักเสบ จึงคันมากที่สุด เกาแล้วเกิด <b>erosion/fissure</b> ปัสสาวะผ่านผิวที่ถลอกจึงแสบแบบ <b>external dysuria</b> และเสียดสีจึงเจ็บเวลาร่วมเพศ การไม่มีกลิ่นตัด BV และทำให้ trichomoniasis ลดน้ำหนักลง เพราะเชื้อราไม่สร้าง amine และ <b>pH ยัง ≤4.5</b>",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"VVC\"</b> และวงคำว่า <b>\"คัน\"</b> กับ <b>\"เจ็บเวลามีเพศสัมพันธ์\"</b> ในสไลด์",
wrong={
"A":"Cervicitis จาก GC/CT ให้<b>ตกขาวมูกหนองหรือไม่มีอาการ</b> dysuria เป็นแบบในท่อปัสสาวะ และคันไม่ใช่อาการเด่น — จะถูกถ้าเป็นหญิง 20 ปี ไม่คัน มีหนองจาก os และ <b>cervix เลือดออกเมื่อแตะ</b>",
"B":"Trichomoniasis คันและมี dyspareunia ได้ แต่ตกขาวควร<b>มาก เหลืองเขียว เป็นฟอง</b> และมักมีกลิ่น — จะถูกถ้าเป็นหญิง 27 ปี ตกขาว 3+ เป็นฟอง คัน 2+ มีกลิ่น และพบ <b>strawberry cervix</b>",
"C":"BV คือ<b>กลิ่นนำ</b> ไม่มีการอักเสบ จึงไม่ควรคัน 3+ หรือมีแผลถลอก — จะถูกถ้าเป็นหญิง 31 ปี ตกขาวเทาบาง 2+ <b>กลิ่นคาว 3+</b> คัน 0 และ clue cell 50%",
"D":"Atrophic vaginitis แสบและเจ็บเวลาร่วมเพศเด่นจาก<b>เยื่อบุบางแห้ง</b> คันได้บ้าง ตกขาวน้อย พบหลังหมดระดูหรือให้นม — จะถูกถ้าเป็นหญิง 60 ปี <b>แห้ง 3+ เจ็บเวลาร่วมเพศ 3+</b> และเยื่อบุซีด"},
trap="เห็น erosion, dysuria, dyspareunia แล้วคิดถึง atrophic vaginitis หรือเริม — ให้ดู<b>คะแนนสูงสุดก่อน</b> คัน 3+ นำทุกอาการ และ <b>\"ไม่มีกลิ่น\"</b> คือคำที่ใส่มาเพื่อตัด BV",
summary=[
"VVC: <b>คัน &gt; แสบ &gt; ตกขาว</b> ไม่มีกลิ่น pH ≤4.5",
"<b>External dysuria</b> = แสบเมื่อปัสสาวะโดนผิวที่ถลอก ต่างจาก cystitis ที่แสบภายในและปัสสาวะบ่อย",
"ตรวจพบ: vulva แดงบวม <b>fissure, excoriation</b> และก้อนขาวติดผนังช่องคลอด",
"<b>Complicated VVC</b>: รุนแรง เป็นซ้ำ non-albicans เบาหวานคุมไม่ได้ ภูมิคุ้มกันต่ำ หรือตั้งครรภ์",
"ไม่ซับซ้อนใช้ <b>fluconazole 150 mg ครั้งเดียว</b> · รุนแรงใช้ topical 7–14 วัน หรือ fluconazole 2 ครั้งห่าง 72 ชม.",
"<i>C. glabrata</i> มักดื้อ fluconazole → <b>boric acid 600 mg สอดช่องคลอด 14 วัน</b> (ห้ามกิน ห้ามใช้ในหญิงตั้งครรภ์)",
"เป็นแผลเจ็บเป็นกลุ่มหรือมีตุ่มน้ำ → <b>ตรวจ HSV PCR</b> ไม่สรุปว่าเกาจนถลอก"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่และตารางแนวทางไทย 2565 ตรงกันที่ คัน แผลถลอก เจ็บเวลาร่วมเพศ ต้นฉบับมี 6 ช้อย เว็บ<b>รวม gonorrhea กับ chlamydia เป็นช้อย A</b> ซึ่งไม่เปลี่ยนคำตอบ",
mnemonic="<b>\"คัน 3+ กลิ่น 0 = Candida · คัน 0 กลิ่น 3+ = BV\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); CDC STI Treatment Guidelines 2021 — Vulvovaginal candidiasis; Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง VVC ใช้ fluconazole ซ้ำไม่ดีขึ้น เพาะได้ <i>C. glabrata</i> → <b>boric acid สอดช่องคลอด 14 วัน</b>",
"หญิงแสบขัด ปัสสาวะบ่อย ปวดหัวหน่าว ไม่คัน ไม่มีตกขาว → <b>acute cystitis</b>",
"หญิงให้นมบุตร ช่องคลอดแห้ง เจ็บเวลาร่วมเพศ pH 6 → <b>atrophic vaginitis จาก estrogen ต่ำ</b>",
"หญิงไข้ มีตุ่มน้ำแตกเป็นแผลเจ็บ 3+ คัน 1+ → <b>genital herpes</b>"])
R('SI133|Ro408|22',
rec='ตัวพิมพ์: "22. discharge 2+ pruritus 3+ erosion 1+ dysuria 1+ dyspareunia 1+ ไม่มีกลิ่น" · ช้อย: 1. atrophic vaginitis · 2. VVC · 3. BV · 4. TV · 5. Gamora · 6. Chlamydia (ช้อย 5–6 อยู่หน้าถัดไป) · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · <b>2. VVC</b> (ตัวแดง = คำตอบ) · รูปที่แปะ: สไลด์ศิริราช "Characteristics of vaginal discharge" (ชื่อสไลด์ไฮไลต์ส้ม มีดอกจันแดง 3 ดอก) · ไฮไลต์: Candidiasis ม่วง (ก้อนคล้ายนมบูด, pseudohyphae, budding yeast) · Bacterial vaginosis เหลือง (กลิ่นเหม็นคาวปลา, สีขาวปนเทา, &gt;4.5, clue cells) · Gonorrhea เขียว (ปัสสาวะอักเสบ มีหนองไหลออกจากท่อปัสสาวะ, Gram-negative diplococci) · Trichomoniasis ส้ม (สีเขียวเหลือง) · ลายมือแดง: วงคำว่า "คัน" และกรอบ "เจ็บเวลามีเพศสัมพันธ์" ในช่อง Candidiasis · ปีกกาครอบทั้งตารางเขียน "จำ" พร้อมข้อความในวงเล็บ [อ่านไม่ออก] · ข้าง pH ของ BV อ่านได้ "pH" ส่วนที่เหลือ [อ่านไม่ออก] · ลายมือในช่อง Trichomoniasis: "+ frothy discharge" และ "+ strawberry cervix"')

F('SI133|Ro408|26',
interp="ตุ่มที่<b>ฝ่ามือ</b>หลังเคยมี<b>แผลที่อวัยวะเพศซึ่งไม่เจ็บ</b> = secondary syphilis ตามหลัง chancre → ถามการตรวจที่<b>ไม่มีประโยชน์</b> ต้องรู้ว่าการตรวจแต่ละอย่างหาเชื้อหรือโรคใด",
why="<i>Treponema pallidum</i> กระจายทางเลือดราว <b>4–10 สัปดาห์หลัง chancre</b> ทำให้มีผื่นรวมฝ่ามือฝ่าเท้า ระยะนี้ปริมาณเชื้อและ antibody สูง <b>VDRL/RPR และ treponemal test จึงบวกแทบทุกราย</b> และหาเชื้อโดยตรงจากรอยโรคชื้นด้วย dark-field หรือ PCR ได้ ส่วน <b>Unna–Pappenheim</b> ย้อม <i>H. ducreyi</i> ของ chancroid และ Donovan bodies ซึ่งไม่ใช่ treponeme จึงไม่ช่วย",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"unna-pappenheim stain\"</b> และเขียนว่า <b>\"ใช้ย้อม Donovan bodies → โรค Granuloma inguinale\"</b>",
wrong={
"B":"ข้อความถูก: PCR จากรอยโรคหา <b>DNA ของ <i>T. pallidum</i></b> ได้โดยตรง ใช้ได้กับ chancre, condyloma lata และ mucous patch แต่ผลลบจากเลือดไม่ช่วยตัดโรค",
"C":"ข้อความถูก: dark-field เห็น <b>spirochete เคลื่อนไหว</b>จาก chancre หรือ condyloma lata จึงเป็น definitive diagnosis แต่ต้องอ่านทันที และไม่ใช้กับรอยโรคในปาก",
"D":"ข้อความถูก: VDRL/RPR <b>reactive แทบทุกราย</b>ในระยะที่ 2 และ titer ใช้ติดตามผล ถ้าลบทั้งที่อาการชัดให้เจือจางซีรัมเพื่อตัด <b>prozone phenomenon</b>",
"E":"ข้อความถูก: treponemal test เช่น <b>TPHA, FTA-ABS, CMIA</b> ใช้ยืนยันผล VDRL/RPR และมักบวกตลอดชีวิต จึงไม่ใช้ติดตามการรักษา"},
trap="Unna–Pappenheim เป็นชื่อที่คุ้นในเรื่องแผลอวัยวะเพศ จึงคิดว่าใช้กับ syphilis ได้ — จำคู่ให้แม่นว่า <b>Unna คู่กับ chancroid/Donovan bodies</b> และ <b>dark-field คู่กับ syphilis</b>",
summary=[
"<b>ผื่นฝ่ามือฝ่าเท้า + เคยมีแผลไม่เจ็บ</b> = secondary syphilis จนกว่าจะพิสูจน์เป็นอื่น",
"อาการอื่น: condyloma lata, mucous patch, <b>patchy (moth-eaten) alopecia</b>, ต่อมน้ำเหลืองโตทั่วตัว",
"ตรวจ: <b>non-treponemal (VDRL/RPR) คู่กับ treponemal test</b> จะเริ่มจากแบบใดก่อนก็ได้",
"Primary syphilis ระยะแรก <b>serology อาจยังลบ</b> → dark-field/PCR จาก chancre หรือตรวจซ้ำ",
"รักษา primary, secondary, early latent: <b>benzathine penicillin G 2.4 ล้านหน่วย IM ครั้งเดียว</b>",
"หาย = titer ลด <b>≥4 เท่า (2 dilution) ใน 12 เดือน</b> · เฝ้าไข้จาก Jarisch–Herxheimer ใน 24 ชม.แรก",
"ตรวจ HIV ทุกราย และรักษา<b>คู่นอนที่สัมผัสใน 90 วัน</b>แม้ผลเลือดลบ"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตรงกัน แม้ผูก Unna–Pappenheim กับ Donovan bodies ขณะที่ไฟล์เฉลยผูกกับ <i>H. ducreyi</i> ทั้งสองแบบ<b>ไม่เกี่ยวกับ syphilis</b> คำว่า VLDL ในต้นฉบับคือ VDRL ที่พิมพ์ผิด",
mnemonic="<b>\"Dark-field–VDRL–TPHA = Syphilis · Unna = Chancroid/Donovan\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Syphilis, Chancroid; Berek & Novak's Gynecology 17th ed. (2025); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง secondary syphilis ฉีดยา 6 ชม. ไข้สูง ปวดกล้ามเนื้อ → <b>Jarisch–Herxheimer reaction ให้ยาลดไข้</b>",
"หญิงครรภ์เป็น syphilis แพ้ penicillin → <b>desensitization แล้วให้ penicillin</b>",
"หญิงผื่นฝ่ามือฝ่าเท้าชัด แต่ RPR ลบ → <b>เจือจางซีรัมหา prozone phenomenon</b>",
"หญิง RPR 1:32 รักษา 12 เดือนเหลือ 1:4 → <b>ตอบสนองดี (ลด 8 เท่า)</b>"])
R('SI133|Ro408|26',
rec='ตัวพิมพ์: "26. มีตุ่มขึ้นที่ palm, sore ก่อนหน้านี้มีตุ่มขึ้นที่ genital no pain อะไรไม่มีประโยชน์" · ช้อย: 1. dark field · 2. treponema · 3. VLDL · 4. unna-pappenheim stain · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน พร้อมตัวชมพู "secondary syphilis" · ช้อย: 1. dark field · 2. treponema + ตัวน้ำเงิน "Treponemal test (TT)" · 3. VLDL + ตัวน้ำเงิน "Nontreponemal test (NTT)" · <b>4. unna-pappenheim stain</b> (ตัวแดง = คำตอบ) + ตัวน้ำเงิน "ใช้ย้อม Donovan bodies → โรค Granuloma inguinale (Klebsiella granulomatis)" · รูปที่แปะ: ตาราง 3.7.1 สรุปอาการหรืออาการแสดง และผลการทดสอบทางห้องปฏิบัติการของโรคซิฟิลิสแต่ละระยะ — ระยะที่ 1 ตรวจพบ chancre: dark-field ใช้ specimen จากแผล chancre, nontreponemal และ treponemal อาจ reactive หรือ nonreactive · ระยะที่ 2 ตรวจพบผื่น body rash, palmoplantar rash, condylomata lata, mucous patch, alopecia ฯลฯ: dark-field ใช้ specimen จาก condylomata lata, nontreponemal Reactive, treponemal Reactive · ระยะแฝง ตรวจไม่พบรอยโรค: dark-field "-", nontreponemal อาจ reactive หรือ nonreactive, treponemal reactive · หัวตาราง: Dark-field = Definitive diagnosis, Treponemal test = Presumptive diagnosis · เชิงอรรถ: early latent = สัมผัสเชื้อมาไม่เกิน 1 ปี, late latent = เกิน 1 ปี')

F('SI133|Ro408|27',
interp="ถามโรคที่<b>พบแล้วต้องรักษาคู่นอนทันที</b> โดยไม่ต้องรอผลตรวจของคู่ → หลักคือ STI จากแบคทีเรียที่<b>แพร่ง่าย คู่มักไม่มีอาการ และยารักษาหายในครั้งเดียว</b>",
why="Gonorrhea ติดต่อง่าย ชายที่ติดเชื้ออาจไม่มีอาการ และหญิงที่ติดซ้ำเสี่ยง PID จึงให้<b>รักษาคู่นอนใน 60 วันแบบ presumptive</b> พร้อมเก็บตัวอย่าง ไม่ต้องรอผล ถ้าคู่มาไม่ได้ใช้ <b>expedited partner therapy (EPT)</b> ด้วย cefixime 800 mg กินครั้งเดียว ส่วน late syphilis พ้นระยะแพร่ทางเพศแล้ว คู่จึง<b>เจาะเลือดก่อน</b> และ wart ไม่มียากำจัด HPV",
tail="ไฟล์เฉลย gonorrhea ส่วนรุ่นพี่ทำตัวแดงทั้ง <b>\"CCV\" และ \"gonorrhea\"</b> แล้วตารางสรุปว่า <b>\"Gonorrhea คือโรคที่เจอแล้วต้องรักษาคู่ทันที\"</b>",
wrong={
"A":"Candida เป็นเชื้อประจำถิ่น รักษาคู่<b>ไม่ลดการเป็นซ้ำ</b> ให้ยาทาเฉพาะคู่ที่มีอาการ — จะถูกถ้าเป็นหญิงที่มีมูกหนองจาก os และ <b>NAAT พบ chlamydia</b> ซึ่งต้องรักษาคู่ทันทีเช่นกัน",
"C":"Late syphilis (เกิน 1 ปี) <b>แทบไม่แพร่ทางเพศสัมพันธ์</b> คู่ระยะยาวจึงตรวจร่างกายและ serology ก่อน — จะถูกถ้าเป็นหญิง <b>primary syphilis</b> ที่มีเพศสัมพันธ์กับคู่เมื่อ 2 สัปดาห์ก่อน",
"D":"Condyloma จาก HPV 6/11 รักษาเฉพาะ<b>ก้อนที่เห็น</b> ไม่มียากำจัดเชื้อในคู่ที่ไม่มีรอยโรค จึงให้คำปรึกษาและตรวจ STI — จะถูกถ้าเป็นหญิงที่มีตกขาวเป็นฟองและ<b>พบ trichomonad</b>",
"E":"BV ครั้งแรก<b>ไม่รักษาคู่เป็น routine</b> ตาม CDC 2021 และ RTCOG 2565 — จะถูกถ้าเป็นหญิง <b>BV เป็นซ้ำ</b>หลายครั้งใน 1 ปี มีคู่ชายคนเดียว ซึ่ง ACOG 2025 ให้พิจารณารักษาคู่พร้อมกัน"},
trap="เห็นคำว่า syphilis แล้วตอบทันที — ต้องอ่านคำว่า <b>\"late\"</b> เพราะ early syphilis รักษาคู่ที่สัมผัสใน 90 วันเลย แต่ late ให้<b>ตรวจเลือดก่อน</b>",
summary=[
"รักษาคู่ทันทีแบบ presumptive: <b>gonorrhea, chlamydia, trichomoniasis, PID, early syphilis, chancroid</b>",
"ช่วงย้อนหลัง <b>60 วัน</b>สำหรับ GC/CT · <b>90 วัน</b>สำหรับ early syphilis",
"EPT = <b>ให้ยาหรือใบสั่งยาผ่านผู้ป่วยไปให้คู่</b>โดยที่แพทย์ยังไม่ได้ตรวจคู่",
"EPT gonorrhea: <b>cefixime 800 mg ครั้งเดียว</b> และเพิ่ม doxycycline ถ้ายังไม่ตัด chlamydia",
"EPT chlamydia: <b>doxycycline 100 mg วันละ 2 ครั้ง 7 วัน</b> หรือ azithromycin 1 g ถ้ากังวลเรื่องกินไม่ครบ",
"<b>Late latent syphilis</b>: benzathine penicillin 2.4 ล้านหน่วย IM สัปดาห์ละครั้ง 3 ครั้ง",
"งดเพศสัมพันธ์ <b>7 วันหลังรักษาทั้งสองฝ่าย</b> และตรวจผู้ป่วยซ้ำที่ 3 เดือน"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — แต่คีย์รุ่นพี่ทำตัวแดง <b>CCV</b> ด้วย โดยตารางที่แปะตีความว่า <b>Chlamydia (CCV)</b> ถ้าต้นฉบับหมายถึง chlamydia จริง ข้อนั้นก็ต้องรักษาคู่เหมือนกัน เว็บใส่เป็น candidiasis จึงเหลือคำตอบเดียว",
mnemonic="<b>\"GC–CT–TV รักษาคู่เลย · Late syphilis เจาะเลือดก่อน · Wart ดูก่อน\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Partner services, Gonococcal infections, Syphilis; RTCOG GY 65-024 (2565); Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง late latent syphilis แต่งงานมา 10 ปี สามีไม่มีอาการ → <b>เจาะ serology สามีก่อน</b>",
"หญิง secondary syphilis คู่ล่าสุด 1 เดือนก่อน RPR ลบ → <b>benzathine penicillin ให้คู่เลย</b>",
"หญิง gonorrhea คู่ชายมีหนองและมาตรวจได้ → <b>ceftriaxone 500 mg IM ดีกว่า EPT แบบกิน</b>",
"หญิง condyloma คู่ไม่มีรอยโรค → <b>ให้คำปรึกษา ไม่ต้องให้ยาคู่</b>"])
R('SI133|Ro408|27',
rec='ตัวพิมพ์: "27. อะไรที่เจอแล้ว ต้องรักษาคู่นอนทันที" · ช้อย: 1. CCV · 2. gonorrhea · 3. late syphillis · 4. condyloma acuminata · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน · <b>1. CCV</b> และ <b>2. gonorrhea</b> (ตัวแดงทั้งสองข้อ) · 3. late syphilis · 4. condyloma acuminata + ตัวชมพู "= HPV" · รูปที่แปะ: ตาราง โรค / ต้องรักษาคู่ทันที? / เหตุผล — Chlamydia (CCV): ใช่ (แนะนำ) เพื่อป้องกันการกลับติดเชื้อ (reinfection) คู่รักควรตรวจและ/หรือรักษา · Gonorrhea: ใช่ คู่รักต้องรักษาทันทีเพื่อป้องกัน reinfection และควรตรวจ STI อื่นร่วมด้วย · Late syphilis: ไม่จำเป็นทันที ต้องตรวจเลือดคู่ก่อน หากติดเชื้อจึงรักษา · Condyloma acuminata (HPV): ไม่จำเป็น HPV อาจหายเอง ไม่บังคับให้รักษาคู่ · "สรุปคำตอบสำหรับคำถาม: ✅ Gonorrhea คือโรคที่เจอแล้วต้องรักษาคู่ทันที"')

F('SI133|Ro408|28',
interp="ตรวจพบ<b>จุดแดง ๆ บน cervix</b> ร่วมกับตกขาวเล็กน้อย = <b>strawberry cervix</b> (colpitis macularis) → ถามการวินิจฉัย เป็นข้อ pattern recognition ของรอยโรคที่จำเพาะ",
why="<i>T. vaginalis</i> เกาะ squamous epithelium แล้วหลั่งสารทำลายเซลล์ ทำให้เส้นเลือดฝอยใต้เยื่อบุขยายและ<b>แตกเป็นจุดเลือดออกเล็ก ๆ</b> กระจายบน cervix และช่องคลอด จึงดูเหมือนผิวสตรอว์เบอร์รี ลักษณะนี้<b>จำเพาะต่อ trichomoniasis มาก</b> แต่เห็นด้วยตาเปล่าเพียง <b>ราว 2%</b> เห็นมากขึ้นเมื่อใช้ colposcope จึงใช้ยืนยันเมื่อพบ แต่ไม่พบก็ตัดโรคไม่ได้ และยังต้องตรวจ wet smear หรือ NAAT",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"TV\"</b> และเขียนตัวชมพูว่า <b>\"strawberry cervix\"</b>",
wrong={
"A":"Ectropion คือ columnar epithelium ยื่นออกมา เห็นเป็น<b>วงแดงเรียบต่อเนื่องรอบ os</b> ไม่ใช่จุดกระจาย และเป็นภาวะปกติ — จะถูกถ้าเป็นหญิง 20 ปี กิน COC ไม่มีอาการ เห็น<b>ปื้นแดงกำมะหยี่รอบ os</b>",
"B":"VVC ทำให้ช่องคลอดแดงและมี<b>ก้อนขาวติดผนัง</b> คันมาก ไม่ทำให้เกิดจุดเลือดออกบน cervix — จะถูกถ้าเป็นหญิงตั้งครรภ์ คัน vulva แดง และเห็น<b>แผ่นขาวคล้ายนมบูด</b>",
"C":"BV <b>ไม่มีการอักเสบ</b> cervix และช่องคลอดจึงสีปกติ มีตกขาวเทาบางเคลือบ — จะถูกถ้าเป็นหญิง 30 ปี เยื่อบุสีชมพูปกติ ตกขาวเทาเหม็นคาว และพบ <b>clue cell มาก</b>",
"E":"Gonococcal cervicitis เห็น<b>หนองจาก endocervical canal</b> cervix บวมแดงและเลือดออกเมื่อแตะ ไม่ใช่จุดแดงกระจาย — จะถูกถ้าเป็นหญิง 22 ปี <b>หนองเหลืองติด swab</b> และ NAAT gonorrhea บวก"},
trap="จุดแดงบน cervix ชวนให้ตอบ ectropion หรือ cervicitis — แยกที่รูปแบบ: <b>จุดเลือดออกเล็กกระจาย</b> = trichomonas · <b>ปื้นแดงเรียบรอบ os</b> = ectropion · <b>หนองจาก os</b> = GC/CT",
summary=[
"<b>Strawberry cervix (colpitis macularis)</b> = จุดเลือดออกเล็กบน cervix จำเพาะต่อ trichomoniasis",
"เห็นด้วยตาเปล่า <b>~2%</b> แต่พบบ่อยขึ้นมากเมื่อดูด้วย colposcope ไม่พบจึงตัดโรคไม่ได้",
"ภาพเต็มของโรค: ตกขาวเหลืองเขียว<b>เป็นฟอง</b> pH &gt;4.5 คัน แสบ และ dyspareunia",
"ยืนยันด้วย <b>wet smear พบตัวว่ายกระตุก</b> ถ้าลบแต่ยังสงสัยให้ส่ง NAAT ซึ่งไวกว่ามาก",
"รักษา: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> (CDC) · RTCOG 2565 มีทางเลือก 2 g ครั้งเดียว",
"<b>รักษาคู่นอน</b> ตรวจ GC, CT, syphilis, HIV และตรวจซ้ำที่ 3 เดือนเพราะติดซ้ำบ่อย",
"แยกจากแผลหรือก้อนที่<b>แตะแล้วเลือดออก</b> ซึ่งต้อง biopsy เพื่อตัดมะเร็งปากมดลูก"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่จดคำว่า strawberry cervix ตรงกัน และเป็น<b>ลักษณะจำเพาะที่ใช้ออกข้อสอบบ่อย</b> \"ตกขาวนิดเดียว\" ไม่ค้านเพราะผู้ป่วยจำนวนมากมีอาการน้อย",
mnemonic="<b>\"สตรอว์เบอร์รี = Trich\"</b> จุดแดง + ฟอง + ตัวว่าย",
guide="CDC STI Treatment Guidelines 2021 — Trichomoniasis; RTCOG GY 65-024 (2565); Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 18 ปี ปื้นแดงกำมะหยี่รอบ os ไม่มีอาการ Pap ปกติ → <b>cervical ectropion ไม่ต้องรักษา</b>",
"หญิง 26 ปี strawberry cervix แต่ wet smear ลบ → <b>ส่ง NAAT for T. vaginalis</b>",
"หญิงหนองจาก os cervix เลือดออกง่าย มีคู่ใหม่ → <b>NAAT GC/CT และรักษา cervicitis</b>",
"หญิง 48 ปี cervix มีแผลนูนเปื่อย แตะแล้วเลือดออก → <b>cervical biopsy</b>"])
R('SI133|Ro408|28',
rec='ตัวพิมพ์: "28. จุดแดงๆบน cervix, มี discharge นิดๆ" · ช้อย: 1. อร่อย · 2. TV · 3. BV · 4. CCV · ไม่มีรูป ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน พร้อมตัวชมพู "strawberry cervix" · ช้อย: 1. อร่อย · <b>2. TV</b> (ตัวแดง = คำตอบ) · 3. BV · 4. CCV · ไม่มีคำอธิบายเพิ่ม')

F('SI133|Ro408|29',
interp="ตุ่มน้ำที่<b>เจ็บ แล้วตกสะเก็ด</b> = genital herpes จาก HSV → ถามข้อความที่<b>ถูกต้อง</b> ต้องรู้ชนิดไวรัส การวินิจฉัย ผลของยา และเกณฑ์ให้ suppressive therapy",
why="HSV เป็น <b>DNA virus</b> ที่ทำให้ keratinocyte หลอมรวมและตาย เมื่อขูดก้นตุ่มน้ำย้อม <b>Tzanck smear</b> จึงเห็น multinucleated giant cell กับ intranuclear inclusion ใต้กล้องได้ แม้ไวต่ำและแยก HSV กับ VZV ไม่ได้ ปัจจุบันจึงใช้ <b>PCR จากแผล</b>เป็นหลัก ไวรัสหลบใน sacral ganglia ซึ่ง acyclovir กำจัดไม่ได้ จึงกลับเป็นซ้ำ",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่เขียน <b>\"yes tzanck smear\"</b> และบอกว่า <b>\"แต่ถ้าให้เท่าที่มี ตอบ1ข้อตอบข้อ2ครับ\"</b>",
wrong={
"A":"Acyclovir ยับยั้ง <b>viral DNA polymerase เฉพาะไวรัสที่กำลังแบ่งตัว</b> ไวรัสแฝงใน ganglia จึงไม่ถูกกำจัด — ไม่มีสถานการณ์ใดที่ยากินทำให้หายขาด เพราะปัจจุบัน<b>ยังไม่มียากำจัด latent HSV</b>",
"C":"Suppressive therapy ไม่ได้กำหนดว่าครบ 1 ปีพอดีแล้วหยุด แต่<b>ทบทวนกับผู้ป่วยทุกปี</b> ตำราไทยที่รุ่นพี่แปะเขียนว่าอย่างน้อย 1 ปีขึ้นไป — จะถูกถ้าเป็นข้อความว่า \"กินต่อเนื่องและ<b>ประเมินซ้ำปีละครั้ง</b>\"",
"D":"HSV อยู่ในวงศ์ <i>Herpesviridae</i> เป็น <b>double-stranded DNA virus</b> มี envelope — ไม่มีสถานการณ์ใดที่เริมเกิดจาก RNA virus เพราะชนิดสารพันธุกรรมคงที่ RNA virus ที่เป็น STI คือ <b>HIV</b> และ hepatitis C",
"E":"เคยเป็นครั้งเดียวแล้วเป็นอีกถือเป็น recurrent episode ก็จริง แต่รุ่นพี่กากบาทเพราะเกณฑ์ที่ใช้เริ่มยากดคือ <b>≥6 ครั้ง/ปี</b> — จะถูกถ้าเป็นหญิงที่มีแผลเริม<b>ตำแหน่งเดิม 7 ครั้ง</b>ในปีที่ผ่านมา"},
trap="ช้อย C คล้ายความจริงเพราะสไลด์พูดถึง <b>\"อย่างน้อย 1 ปี\"</b> — คำที่ทำให้ผิดคือ <b>\"exactly … then stop\"</b> ส่วน B ดูเก่าแต่ถูก เพราะถามว่าเห็นได้ไหม ไม่ได้ถามว่าดีที่สุดไหม",
summary=[
"HSV-1 และ HSV-2 เป็น <b>dsDNA virus</b> · HSV-2 กำเริบที่อวัยวะเพศบ่อยกว่า HSV-1",
"ลำดับรอยโรค: ตุ่มน้ำเป็นกลุ่มบนพื้นแดง → <b>แผลตื้นเจ็บ → ตกสะเก็ด</b> → หายโดยไม่เป็นแผลเป็น",
"Tzanck: <b>multinucleated giant cell</b> · ตรวจที่ดีที่สุด = <b>PCR/NAAT จากแผล</b>",
"ครั้งแรก: <b>acyclovir 400 mg วันละ 3 ครั้ง 7–10 วัน</b> หรือ valacyclovir 1 g วันละ 2 ครั้ง",
"กำเริบ: acyclovir <b>800 mg วันละ 3 ครั้ง 2 วัน</b> หรือวันละ 2 ครั้ง 5 วัน เริ่มภายใน 1 วันของรอยโรค",
"กำเริบบ่อย: <b>acyclovir 400 mg วันละ 2 ครั้ง</b>ทุกวัน แล้วประเมินซ้ำทุกปี",
"เริมครั้งแรกอาจมีไข้ ต่อมน้ำเหลืองโต <b>ปัสสาวะไม่ออก</b> หรือ aseptic meningitis ร่วมด้วย"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่ตอบข้อเดียวกัน แต่เตือนว่า<b>จำช้อยข้อ 3 ได้ไม่ครบ</b> ถ้าข้อสอบจริงเขียนว่ากินยากดอย่างน้อย 1 ปี ข้อนั้นจะถูกตามตำราไทยด้วย · ช้อย A เติมเพิ่ม",
mnemonic="<b>\"HSV = DNA + Tzanck เห็นเซลล์ยักษ์ + แฝงไม่หายขาด + 6 ครั้ง/ปีให้ยากด\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Genital herpes; Berek & Novak's Gynecology 17th ed. (2025); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิงเริมครั้งแรก ปวดมาก ปัสสาวะไม่ออก → <b>ใส่สายสวนชั่วคราว + acyclovir + ยาแก้ปวด</b>",
"หญิง HIV แผลเริมใหญ่ไม่ดีขึ้นหลัง acyclovir ครบ → <b>ตรวจดื้อยา ใช้ foscarnet</b>",
"หญิงตุ่มน้ำที่ก้นเรียงตาม dermatome ข้างเดียว Tzanck บวก → <b>herpes zoster แยกด้วย PCR</b>",
"หญิงไม่มีอาการ ขอเจาะ HSV IgG เพื่อคัดกรอง → <b>ไม่แนะนำให้ตรวจเป็น routine</b>"])
R('SI133|Ro408|29',
rec='ตัวพิมพ์: "29. มีตุ่ม เจ็บ ผ่านไปซักพักตกสะเก็ด อะไรถูกต้องเกี่ยวกับโรคนี้" · ช้อย: 1. เป็น RNA virus · 2. ส่องเห็นใต้กล้อง · 3. ถ้าเป็นเรื้อรังให้ยากด 1 ปี · 4. recurrence หมายถึง เป็น 1 รอบแล้วก็เป็นอีก 1 รอบก็นับแล้ว · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน พร้อมตัวแดง "Herpes simplex DNA virus" · 1. เป็น RNA virus <b>x</b> (แดง) · <b>2. ส่องเห็นใต้กล้อง</b> + ตัวเขียว "(yes tzanck smear)" = คำตอบ · 3. ถ้าเป็นเรื้อรังให้ยากด 1 ปี + ตัวเขียว "(suppressive รับประทานอย่างน้อย1ปีขึ้นไป ไม่แน่ใจช้อยส์เต็ม)" · 4. recurrence หมายถึง เป็น 1 รอบแล้วก็เป็นอีก 1 รอบก็นับแล้ว + ตัวแดง "x(ในกรณีนี้นับที่6ครั้งต่อปี โดย recurrence &gt; suppressive therapy )" · ตัวแดง: "โจทย์นี้ไม่แน่ใจ choice เต็มข้อ3นะครับ ระวังตอนสอบจริงเปลี่ยนจากนี้ แต่ถ้าให้เท่าที่มี ตอบ1ข้อตอบข้อ2ครับ" · รูปซ้าย (อังกฤษ) "General principles of antiviral treatment": Goals — Decrease in duration and severity of infection (most effective if initiated within 72 hours of onset), Reduction of viral shedding · Mechanism: inhibition of viral replication · Agents — Acyclovir (Oral: first-line; IV: severe infections), Valacyclovir, Famciclovir, Foscarnet: for acyclovir-resistant HSV-1 · Prophylaxis: indicated in the case of frequent or severe relapses, particularly in patients without prodromal symptoms; Long-term suppressive therapy with (val)acyclovir · รูปขวา: ตำราไทยหัวข้อ "2. รอยโรคเริมที่อวัยวะเพศกลับเป็นซ้ำ (Recurrent episode genital herpes)" (ภาพไม่คม อ่านได้บางส่วน) — ตรวจ: Tzank smear, Pap smear, viral culture, HSV antigen detection และ HSV DNA detection โดยวิธี PCR · ติดเชื้อครั้งแรก: Acyclovir 400 มิลลิกรัม วันละ 3 ครั้ง 7-10 วัน หรือ Acyclovir 200 มิลลิกรัม วันละ 5 ครั้ง 7-10 วัน หรือ Famciclovir 250 มิลลิกรัม วันละ 3 ครั้ง 7-10 วัน หรือ Valacyclovir 1 กรัม วันละ 2 ครั้ง 7-10 วัน · กลับเป็นซ้ำ: Acyclovir 400 วันละ 3 ครั้ง 5 วัน / 800 วันละ 2 ครั้ง 5 วัน / 800 วันละ 3 ครั้ง 2 วัน, Famciclovir 125 วันละ 2 ครั้ง 5 วัน / 1 [หน่วยไม่ชัด] วันละ 2 ครั้ง 1 วัน, Valacyclovir 500 วันละ 2 ครั้ง 3 วัน / 1 กรัม วันละครั้ง 5 วัน · ขีดเส้นใต้แดงและวงที่ "มากกว่า 6 ครั้งต่อปี" และ "1 ปีขึ้นไป": ควรได้รับยารับประทานติดต่อกันอย่างน้อย 1 ปีขึ้นไป · Acyclovir 400 มิลลิกรัม รับประทานวันละ 2 ครั้ง หรือ …')
T('SI133|Ro408|21',['Vaginitis & STI'])
save('A9_4')
