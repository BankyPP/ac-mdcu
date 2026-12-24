"""helper สร้างข้อ Unit L29.1 URO · Benign Prostatic Hyperplasia แบบ 78/Gen Sx (ต้นแบบ L26/L34) — ไฟล์สไลด์เดียว (96 หน้า · ไฮไลต์ชมพู/ม่วง + ลายมือครีม/ขาว/น้ำเงิน)
from l29_1_common import mk, save · mk(Q, n, pages, stem=…, opts=[…], interp=…, why=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
pages = เลขหน้าสไลด์ (int) · ans/tags จาก parts/L29.1_orig.json (PLAN) · notes/kimg/src จาก parts/notes_L29_1_pages.py · ห้ามใช้หน้า 1 (ปก) 3 (สารบัญ) 2 21 27 31 34 40 43 (สไลด์มุก)"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'parts')
from notes_L29_1_pages import PG
O = {q['n']: q for q in json.load(open(R + 'parts/L29.1_orig.json', encoding='utf-8'))['QB']}
PLAN = json.load(open(R + 'parts/PLAN_L29.1.json', encoding='utf-8'))['qs']
EX = {1, 2, 3, 21, 27, 31, 34, 40, 43}
def notes(pages):
    out = []
    for p in pages:
        t, im, hw = PG[p]
        out.append(f'สไลด์หน้า {p} — ตัวพิมพ์: {t}')
        if im: out.append(f'รูปในสไลด์หน้า {p}: {im}')
        out.append(f'ลายมือ/ไฮไลต์หน้า {p}: {hw}')
    out.append('สัญลักษณ์คณะ: ไม่มีสัญลักษณ์ที่พิมพ์มากับสไลด์ (ดาว/สามเหลี่ยม/วงกลม) และไม่มีกากบาท → ถือเป็นหน้าสำคัญทุกหน้า · ไฮไลต์ชมพู/ม่วง กรอบ/ขีดเส้นใต้ และลายมือครีม/ขาว/น้ำเงินเป็นของผู้จด (jodx78)')
    return '<br>'.join(out)
def src(pages):
    hw = any(not PG[p][2].startswith('ไม่มีลายมือ') for p in pages)
    kinds = 'ตัวพิมพ์' + (' + รูป' if any(PG[p][1] and not PG[p][1].startswith('ไม่มีรูป') for p in pages) else '') + (' + ลายมือ/ไฮไลต์' if hw else ' · ไม่มีลายมือ')
    return f'L29.1 BPH Management · สไลด์หน้า {", ".join(map(str, pages))} · ไม่มีสัญลักษณ์คณะ · {kinds}'
def mk(Q, n, pages, **f):
    o = O[n]
    assert not (set(pages) & EX) and sorted(pages) == sorted(set(pages)), (n, 'ปก สารบัญ สไลด์มุก ไม่ออก')
    assert set(pages) <= set(PLAN[str(n)]['pages']), (n, 'หน้าไม่ตรงแผน', pages, PLAN[str(n)]['pages'])
    assert len(f['opts']) == 5
    q = {'stem': f['stem'], 'opts': f['opts'], 'ans': o['ans'], 'notes': notes(pages),
         'kimg': [f'l291_p{p}' for p in pages], 'src': src(pages), 'tags': o['tags']}
    for k in ('interp', 'why', 'wrong', 'trap', 'summary', 'opinion', 'mnemonic', 'guide', 'variants'):
        q[k] = f[k]
    a = o['ans']; L = [len(x) for x in q['opts']]
    warn = '  ⚠ ช้อยถูกยาวสุด/เท่า' if L[a] >= max(L[i] for i in range(5) if i != a) else ''
    print(f"{n}: {len(q['stem'].split())} คำ · เฉลย {'ABCDE'[a]} · ช้อย {L}{warn}")
    Q[str(n)] = q
def save(Q, path):
    json.dump(Q, open(R + path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', path, len(Q))
