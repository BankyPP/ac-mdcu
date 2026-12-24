# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L99.07 Cerebrovascular Disease (Subspe · term 10 ธ.ค. 2026)
# สไลด์ L27_Cerebrovascular_Disease_jodx78.pdf (68 หน้า สไลด์ละหน้า · นพ.ปกฤษณ์ จิตตภิรมย์ศักดิ์ หน่วยประสาทศัลยศาสตร์ รพ.จุฬาฯ)
#   ไฮไลต์เหลือง/ม่วง/น้ำตาล + ลายมือน้ำเงินเข้ม (ไทย+อังกฤษ) + ดาวแดงวาดมือ (p6, p8, p16, p20, p28, p62) → รูป img/l9907_p<N>.jpg (1100 px · เบลอแถบชื่อบนฟิล์ม p50, p52)
#   p12 (ตาราง MRI signal ของ ICH) มีกากบาทแดง × + ลายมือ "(ไม่ท่อง)" → ถือเป็น ❌ ไม่ออก (ไม่ใช้ใน Unit round)
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L99.07/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L99.07', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
