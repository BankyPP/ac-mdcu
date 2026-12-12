"""helper สร้างข้อ Unit L32 Common pediatric urologic problems แบบ 78/Gen Sx (ต้นแบบ L28) — ไฟล์สไลด์เดียว (78 · 66 หน้า)
from l32_common import mk, save · mk(Q, n, pages, stem=…, opts=[…], interp=…, why=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
pages = เลขหน้าสไลด์ (int) · ans/tags จาก parts/L32_orig.json (PLAN) · notes/kimg/src จาก parts/notes_L32_pages.py · ห้ามใช้หน้า 1 (ปก) 2 (สารบัญ) 66 (ปิดท้าย)"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'parts')
from notes_L32_pages import PG
O = {q['n']: q for q in json.load(open(R + 'parts/L32_orig.json', encoding='utf-8'))['QB']}
STAR = set()  # L32 ไม่มีสัญลักษณ์คณะพิมพ์มา/กากบาท (★ แดง p42 + ★ น้ำเงิน p21 + วงรีแดง p26 เป็นลายมือ)
def notes(pages):
    out = []
    for p in pages:
        t, im, hw = PG[p]
        out.append(f'สไลด์หน้า {p} — ตัวพิมพ์: {t}')
        if im: out.append(f'รูปในสไลด์หน้า {p}: {im}')
        out.append(f'ลายมือ/ไฮไลต์หน้า {p}: {hw}')
    out.append('สัญลักษณ์คณะ: ไม่มีสัญลักษณ์ที่พิมพ์มากับสไลด์ (ดาว/สามเหลี่ยม/วงกลม) และไม่มีกากบาท → ถือเป็นหน้าสำคัญทุกหน้า' + (' · ★/วงแดงในหน้านี้เป็นลายมือเน้นของผู้จด' if {21, 26, 42} & set(pages) else ''))
    return '<br>'.join(out)
def src(pages):
    hw = any(not PG[p][2].startswith('ไม่มีลายมือ') for p in pages)
    kinds = 'ตัวพิมพ์' + (' + ลายมือ + ไฮไลต์' if hw else '') + (' + รูป' if any(PG[p][1] for p in pages) else '')
    return f'L32 Common pediatric urologic problems · สไลด์หน้า {", ".join(map(str, pages))} · ไม่มีสัญลักษณ์คณะ · {kinds}'
def mk(Q, n, pages, **f):
    o = O[n]
    assert not ({1, 2, 66} & set(pages)), (n, 'หน้า 1 = ปก · 2 = สารบัญ · 66 = ปิดท้าย')
    assert len(f['opts']) == 5
    q = {'stem': f['stem'], 'opts': f['opts'], 'ans': o['ans'], 'notes': notes(pages),
         'kimg': [f'l32_p{p}' for p in pages], 'src': src(pages), 'tags': o['tags']}
    for k in ('interp', 'why', 'wrong', 'trap', 'summary', 'opinion', 'mnemonic', 'guide', 'variants'):
        q[k] = f[k]
    a = o['ans']; L = [len(x) for x in q['opts']]
    warn = '  ⚠ ช้อยถูกยาวสุด/เท่า' if L[a] >= max(L[i] for i in range(5) if i != a) else ''
    print(f"{n}: {len(q['stem'].split())} คำ · เฉลย {'ABCDE'[a]} · ช้อย {L}{warn}")
    Q[str(n)] = q
def save(Q, path):
    json.dump(Q, open(R + path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', path, len(Q))
