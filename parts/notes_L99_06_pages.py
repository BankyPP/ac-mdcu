# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L99.06 UTI + STD (Subspe · term 12 ธ.ค. 2026)
# สไลด์ L31_UTI-STD_78.pdf (59 หน้า สไลด์ละหน้า · นพ.เพียว โพธิ์พันธ์ Urology)
#   ไฮไลต์น้ำตาลทอง + ม่วง + ชมพู/เทา (บางหน้า) · ลายมือน้ำเงิน (ไทย+อังกฤษ) · ดาวแดงวาดมือ p45 · ลายมือแดง \"★ pathognomonic\" p30 · ไม่มีสัญลักษณ์คณะพิมพ์มา · ไม่มีกากบาท
#   p19, p25, p42 = หน้าคั่นหัวข้อ · p33 = หน้าภาพ DJ stent/PCN · p58–p59 = ภาพนิ่งจากละครปิดท้าย (ไม่เกี่ยวเนื้อหา ไม่นำขึ้นเว็บ) · ฟิล์ม p23, p30 มาจาก Wikipedia/MedPix/Radiopaedia ไม่มีชื่อ/HN → ไม่ต้องเบลอ
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L99.06/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L99.06', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
