# ตัวพิมพ์ครบทั้งหน้า + รูปในสไลด์ + ลายมือ/ไฮไลต์ ของ L32 Common pediatric urologic problems (Subspe · term 12 ธ.ค. 2026)
# สไลด์ L32_Ped_urology_78.pdf (66 หน้า สไลด์ละหน้า · พญ.ชนาธี บุณยรัตเวช Urology)
#   ไฮไลต์ม่วง · ลายมือน้ำเงิน (ไทย+อังกฤษ) · ★ แดงวาดมือ p42 · ★ น้ำเงิน "ต้องมีเสมอ" p21 · วงรีแดงวาดมือ p26 · ไม่มีสัญลักษณ์คณะพิมพ์มา · ไม่มีกากบาท
#   p1 ปก · p2 สารบัญ · p3, p15, p20, p28, p38, p54 = หน้าคั่นหัวข้อ (p15 มีลายมือนิยาม paraphimosis) · p43 = p42 เน้นทีละส่วน · p63 = p58 เน้นทีละส่วน · p66 ปิดท้าย
#   ฟิล์ม p46 p60 p62 ไม่มีชื่อ/HN/วันเกิด → ไม่ต้องเบลอ
# PG[N] = (ตัวพิมพ์, รูปในสไลด์ หรือ None, ลายมือ + ไฮไลต์) — parts/notes_pg/L32/*.json
import json as _j, glob as _g, os as _o
PG = {}
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'notes_pg', 'L32', '*.json'))):
    for _k, _v in _j.load(open(_f, encoding='utf-8')).items():
        PG[int(_k)] = tuple(_v)
