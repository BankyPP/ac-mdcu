# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L34 PLASTIC · Craniofacial Anomalies and Cleft Lip and Palate (Subspe · term 19 ธ.ค. 2026)
# สไลด์ L38_Craniofacial_Cleft.pdf (36 หน้า · Chutima Jirapinyo, MD · Princess Sirindhorn Craniofacial Center)
#   สไลด์ทำใหม่ ไม่มีไฮไลต์/ลายมือ/สัญลักษณ์คณะ · p19 caption = "Caption" (placeholder) · p36 = 3 คำถามท้ายบท · p13 p14 p30 ภาพล้วน
#   เบลอตาเด็กในเว็บ p6 p13 · ไม่เบลอ p25 (รูปวารสาร Derderian 2012 · Apert มีแถบดำเดิม) · สร้าง a.json ด้วย parts/notes_pg/L34/mk.py
# PG[N] = (ตัวพิมพ์, รูปในสไลด์, ลายมือ + ไฮไลต์) — parts/notes_pg/L34/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L34', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
