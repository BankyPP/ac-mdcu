# R04 OSCE + MEQ (2) — ครบแล้ว 27 ธ.ค. 2026
- Resource R04 (แท็บ MEQ + OSCE) · Round I/O 16 หน้า: `io_1–io_5.py` → `python3 parts/r04/build_io.py` → `data_subspe/io.js`
- Unit OSCE 100 ข้อ (`osce_q01–q09.py`) · Unit MEQ 150 ข้อ (`meq_q01–q12.py`) → `python3 parts/r04/build.py` → `data_subspe/unit_R04-{OSCE,MEQ}.js`
- เติมช่องที่สั้น: `osce_fx.py`, `meq_fx.py` (คีย์อธิบายใน build.py) → ตรวจทุกครั้งด้วย `python3 parts/r04/fxview.py MEQ|OSCE [จากข้อ]`
- `-j` ใน build.py = พิมพ์จุดที่ต่อข้อความติดกัน · `-v` = ความยาวรวมต่อข้อ
- ส่งขึ้นเว็บ: `bash parts/r04/ship.sh "ข้อความ"` (ตรวจ → commit → rebase → build → push ราว 4 นาที)
- เพิ่มข้อ: ต่อเลขข้อเดิมในไฟล์ใหม่ `<tab>_qNN.py` ห้ามแทรกหรือสลับเลข เพราะคะแนนผูกกับเลขข้อ · จำนวนรวมต่อแท็บลงท้าย -50 หรือ -00
