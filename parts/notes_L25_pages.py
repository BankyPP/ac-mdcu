# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L25 Gut obstruction (Subspe · term 18 ธ.ค. 2026)
# สไลด์ __L25_Gut_Obstruction_jodx78.pdf (74 หน้า สไลด์ละหน้า · Pediatric surgery)
#   ไฮไลต์เหลือง/ม่วง · ลายมือชมพู/น้ำเงิน/เหลือง · ★ แดงวาดมือ p10 (★★) และ p36 · ลายมือน้ำเงิน ★ p17, p37 · ไม่มีสัญลักษณ์คณะพิมพ์มา · ไม่มีกากบาท
#   p1 วัตถุประสงค์ · p74 ปิดท้าย · p31, p41–42, p45–54 = รูปถ่ายจอที่ผู้จด 78 แทรก (ARM, Hirschsprung pull-through, colostomy, X-ray)
#   ชื่อ/HN บนฟิล์ม p24 p40 p57 p58 p65 p70 เบลอแล้ว (18 ธ.ค. 2026) · ใบหน้าผู้ป่วย p5 p6 p14 p69 เบลอมาแต่เดิม
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L25/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L25', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
