# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L99.08 Brain Tumors (Subspe · term 11 ธ.ค. 2026)
# สไลด์ L26_Brain_Tumors_jodx78.pdf (26 หน้า สไลด์ละหน้า · นพ.รุ่งศักดิ์ ศิวานุวัฒน์ Neurosurgery)
#   ไฮไลต์ชมพู + กรอบเหลือง + ลายมือเหลือง/ขาว (ไทย+อังกฤษ) + ลายมือน้ำเงินบางหน้า (p11, p14, p22, p23) · ไม่มีสัญลักษณ์คณะ (ดาว/สามเหลี่ยม/วงกลม) · ไม่มีกากบาท
#   p11 = ภาพถ่ายจอสไลด์ WHO 2021 ที่ฉายในห้อง · p26 = Thank you · เบลอชื่อ/ข้อมูลผู้ป่วยบนฟิล์ม p8, p10, p15, p19, p25
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L99.08/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L99.08', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
