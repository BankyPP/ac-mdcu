# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L29 Common problems in Pediatric Surgery (Subspe · term 28 พ.ย. 2026)
# 2 ไฟล์ของสไลด์ชุดเดียวกัน (42 สไลด์ เรียง 1:1 · Nimmita Srisan, MD · 2025/2026):
#   ไฟล์ 79 = L29_PED_01_Common_Problems_in_PedSx_79.pdf (handout 4 สไลด์/หน้า + ลายมือ) → รูป img/l29h_p<N>.jpg (ครอปทีละสไลด์)
#   ไฟล์ 78 = L29_Common_Ped_Surg_78.pdf (1 สไลด์/หน้า + ไฮไลต์ม่วง + ลายมือ) → รูป img/l29_p<N>.jpg
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ/ไฮไลต์ไฟล์ 78, ลายมือ/ไฮไลต์ไฟล์ 79) — parts/notes_pg/L29/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L29', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
