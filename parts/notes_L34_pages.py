# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ขีดเส้น ของ L34 COLO · Colorectal Cancer (Subspe · term 19 ธ.ค. 2026)
# สไลด์ L34_Colorectal_cancer_78.pdf (90 หน้า สไลด์ละหน้า · Chucheep Sahakitrungruang, MD)
#   ขีดเส้นแดง/ไฮไลต์ชมพู · ลายมือน้ำเงิน + ขาว · p2 เคสนำ (ชาย 60 ปี mid-rectal mass 7 cm fixed) · p64 เคส MRI EMVI+/threatened CRM
#   p14 p88 เบลอข้อมูลผู้ป่วยในเว็บ · หน้าคั่น/รูปล้วน: p4 p12 p13 p18 p26 p56 p78 p90
# PG[N] = (ตัวพิมพ์, รูปในสไลด์, ลายมือ + ขีดเส้น/ไฮไลต์) — parts/notes_pg/L34/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L34', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
