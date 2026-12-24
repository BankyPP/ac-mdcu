# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L99.05 Urolithiasis (Subspe · term 12 ธ.ค. 2026)
# สไลด์ L30_Urolithiasis_jodx78.pdf (45 หน้า สไลด์ละหน้า · ผศ.นพ.สุพจน์ รัชชานนท์ Urology)
#   ไฮไลต์เหลือง + ม่วง (ทับกันเป็นน้ำตาลทอง) + เส้นใต้น้ำเงิน + ลายมือน้ำเงิน (ไทย+อังกฤษ) · หน้าพื้นดำ (p36–p43 ภาพหน้าจอ) ลายมือเหลือง · ดาวแดงวาดมือ p6, p33 · ไม่มีสัญลักษณ์คณะพิมพ์มา · ไม่มีกากบาท
#   p11 = สไลด์พื้นดำ URIC ACID STONE · p25, p26 = หน้ารูปไม่มีตัวพิมพ์ · เบลอป้าย/ลายมือบนฟิล์ม p22, p24 (parts/blur_l9905.py)
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L99.05/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L99.05', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
