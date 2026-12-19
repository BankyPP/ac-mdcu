# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L33.2 URO · Prostate Cancer (Subspe · term 19 ธ.ค. 2026)
# สไลด์ L33.2_Prostate_cancer_jodx78.pdf (49 หน้า สไลด์ละหน้า · Julin Opanuraks, M.D.)
#   ไฮไลต์ม่วง (ตัวกลายเป็นชมพู) + ชมพู · ลายมือสีครีม/ขาว + น้ำเงินเข้ม (p7 p12 p40) · ไม่มีสัญลักษณ์คณะพิมพ์มา
#   p1 ปก · p2–p3 = สไลด์มุก (แบบทดสอบจิตวิทยา + เฉลย) ไม่ต้องออกข้อ · p44 การ์ตูนให้กำลังใจ \"DON'T EVER GIVE UP\"
#   p19 หน้าคั่น \"การวินิจฉัยโรค\" · ไม่มีฟิล์มที่มีข้อมูลผู้ป่วย → ไม่ต้องเบลอ
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L33.2/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L33.2', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
