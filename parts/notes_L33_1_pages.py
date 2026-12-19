# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L33.1 URO · Benign Prostatic Hyperplasia (Subspe · term 19 ธ.ค. 2026)
# สไลด์ L33.1_BPH_jodx78.pdf (96 หน้า สไลด์ละหน้า · นพ.จุลินทร์ โอภานุรักษ์ Urology)
#   ไฮไลต์ชมพู + ม่วง · ลายมือสีครีม/ขาว (หลัก) + น้ำเงินเข้มบางหน้า (p5 p48 p49 p55) · กรอบ/วงกลม/ขีดเส้นใต้สีครีม · ไม่มีสัญลักษณ์คณะพิมพ์มา
#   ลายมือหนาแน่นช่วง p4–p56 · p57–p96 แทบไม่มีลายมือ (มีไฮไลต์ p86 p88 p90)
#   p1 ปก · p3 สารบัญ (เมนู Prostate gland / BPH / LUTS & IPSS / Diagnosis / Treatment / Case 2–4 / Prevention)
#   สไลด์มุก/การ์ตูนไม่มีเนื้อหา: p2 p21 p27 p31 p34 p40 p43 · การ์ตูนอาการ p20 p23 p24 p29 p30 p33 p36 p37 p39
#   p56 มีลายมือ "×" + "↓" มุมซ้ายบน (ไม่มีคำอธิบาย) · p63 = p13 · p67 = p14 · p75 = p58 (สไลด์ซ้ำในส่วน Case)
#   ไม่มีฟิล์มที่มีข้อมูลผู้ป่วย → ไม่ต้องเบลอ
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L33.1/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L33.1', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
