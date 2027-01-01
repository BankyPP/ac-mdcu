/* Morning round MEQ — OB-GYN Y4 MDCU (ผู้ใช้สั่ง 1 ม.ค. 2027) · วันละ 1 เคสเต็ม แต่ละคนได้ไม่เหมือนกัน · กติกาเต็มอยู่ใน site/osce.js (mornCase)
   acmap = เคสในคลังที่เป็นเรื่องเดียวกัน (รวมกับเคส R02) → นับเป็นเคสเดียว ออกครั้งเดียวตลอดวอร์ด · key "ชุด|Ro|ข้อ" → รหัสเคส R02
   เคส R02 ข้อ 1–9 อยู่ในคลังแล้ว (ชุด "ไฟล์ดำ") · ข้อ 10–31 อยู่ใน morn_meq_r02*.js */
QB.push({acmap:{
"ไฟล์ดำ||ข้อ 3":"3","ไฟล์ดำ||ข้อ 6":"6","ไฟล์ดำ||ข้อ 7":"7",
"MDCU77|RoA|MEQ 1":"7","MDCU78|RoB|1":"7","MDCU79|RoB|ข้อ 1":"7","MDCU79|RoD|ข้อ 2":"7",
"MDCU77|RoA|Long case 1":"12","MDCU77|RoB|Long case OB":"3","MDCU77|RoD|Long 2":"6",
"MDCU77|RoC|2":"22","MDCU75|RoB|MEQ Gyne":"22",
"MDCU78|RoB|3":"23","MDCU75|RoD|MEQ 2":"23","MDCU78|RoC|2":"21","MDCU78|RoC|4":"20","MDCU78|RoD|4 (วัยรุ่น)":"20",
"MDCU78|RoC|3":"18","MDCU77|RoC|1":"18","MDCU75|RoB|Long case OB":"18","MDCU78|RoD|1":"17","MDCU75|RoB|MEQ OB":"27",
"MDCU77|RoA|MEQ 2":"9A","MDCU79|RoC|ข้อ 4":"9A","MDCU79|RoD|ข้อ 3":"4A","MDCU76|RoB|Long case 1":"4B",
"MDCU78|RoB|2":"ectopic28","MDCU76|RoB|MEQ 1":"ectopic28","MDCU79|RoB|ข้อ 4":"pmb52","MDCU76|RoB|MEQ 2":"pmb52",
"MDCU78|RoD|2":"pprom30","MDCU79|RoD|ข้อ 4":"pprom30"},
keyByTitle:{"AUB at 43":"4A","Adenomyosis —":"4B","Genital ulcers":"9A","Heart disease":"9B"}});
