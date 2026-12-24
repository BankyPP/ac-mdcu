# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L24 Genitourinary tumors (Subspe · term 28 พ.ย. 2026)
# สไลด์ __L24_Genitourinary_tumor_78.pdf (88 หน้า · ลายมือน้ำเงิน/ชมพู) → PG[N] · รูป img/l24_p<N>.jpg
# ชีท "เนื้องอกของทางเดินปัสสาวะและระบบสืบพันธุ์ชาย" (28 หน้า ตัวพิมพ์สแกน) → PG['sN'] (N = เลขหน้าที่พิมพ์ในชีท) · รูป img/l24s_p<N>.jpg
# PG[p] = (ตัวพิมพ์, รูปในหน้า หรือ None, ลายมือ + ไฮไลต์) · ถอดจากรูปครบทุกคำ — parts/notes_pg/L24/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L24', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[_k if _k.startswith('s') else int(_k)] = tuple(_v)
