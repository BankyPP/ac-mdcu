# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L37 PLASTIC · Cancer of Oral Cavity (Subspe · term 19 ธ.ค. 2026)
# สไลด์ L37_Intraoral_cancer_78_part1_p1-22.pdf + part2_p23-43.pdf (รวม 43 หน้า เลขต่อเนื่อง · Pasu Promniyom, MD)
#   ไฮไลต์แดง · ลายมือขาว (+ น้ำเงิน p41) · p2 เคสนำ (ชาย 63 ปี painless ulcerative mass ลิ้นซ้าย) · p28–p34 ภาพผ่าตัด/flap (ไม่มีตัวพิมพ์) · p43 Thank you
#   เบลอตาผู้ป่วยในเว็บ p21 p35 p36 p39 + ตัวเลข \"2543…\" p39
# PG[N] = (ตัวพิมพ์, รูปในสไลด์, ลายมือ + ไฮไลต์) — parts/notes_pg/L37/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L37', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
