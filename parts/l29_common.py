"""helper สร้างข้อ Unit L29 แบบ 78/Gen Sx (ต้นแบบ L28)
from l29_common import mk, save · mk(Q, n, pages, stem=…, opts=[…], interp=…, why=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
pages = เลขสไลด์ (int 1–42) — แต่ละสไลด์ได้รูป 2 ไฟล์ (79: l29h_pN · 78: l29_pN) + notes ตัวพิมพ์ + ลายมือทั้งสองไฟล์ · ans/tags จาก parts/L29_orig.json (PLAN)"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'parts')
from notes_L29_pages import PG
O = {q['n']: q for q in json.load(open(R + 'parts/L29_orig.json', encoding='utf-8'))['QB']}
def notes(pages):
    out = []
    for p in pages:
        t, im, h78, h79 = PG[p]
        out.append(f'สไลด์หน้า {p} — ตัวพิมพ์: {t}')
        if im: out.append(f'รูปในสไลด์หน้า {p}: {im}')
        out.append(f'ลายมือ/ไฮไลต์ไฟล์ 79 หน้า {p}: {h79}')
        out.append(f'ลายมือ/ไฮไลต์ไฟล์ 78 หน้า {p}: {h78}')
    fac = any('สัญลักษณ์คณะ' in (PG[p][2] or '') + (PG[p][3] or '') for p in pages)
    out.append('สัญลักษณ์คณะ: ตามที่ระบุในลายมือ/ไฮไลต์ของหน้าข้างบน' if fac else 'สัญลักษณ์คณะ: ไม่มีในหน้าที่อ้าง')
    return '<br>'.join(out)
def kimg(pages):
    k = []
    for p in pages: k += [f'l29h_p{p}', f'l29_p{p}']
    return k
def src(pages):
    fac = any('สัญลักษณ์คณะ' in (PG[p][2] or '') + (PG[p][3] or '') for p in pages)
    kinds = 'ตัวพิมพ์ + ลายมือ/ไฮไลต์ (ไฟล์ 79 + 78)' + (' + รูป' if any(PG[p][1] for p in pages) else '')
    return f'L29 Common problems in Pediatric Surgery · สไลด์หน้า {", ".join(map(str, pages))} (รูปไฟล์ 79 + ไฟล์ 78) · {"มีสัญลักษณ์คณะ (ดู notes)" if fac else "ไม่มีสัญลักษณ์คณะ"} · {kinds}'
def mk(Q, n, pages, **f):
    o = O[n]
    assert len(f['opts']) == 5
    q = {'stem': f['stem'], 'opts': f['opts'], 'ans': o['ans'], 'notes': notes(pages),
         'kimg': kimg(pages), 'src': src(pages), 'tags': o['tags']}
    for k in ('interp', 'why', 'wrong', 'trap', 'summary', 'opinion', 'mnemonic', 'guide', 'variants'):
        q[k] = f[k]
    a = o['ans']; L = [len(x) for x in q['opts']]
    warn = '  ⚠ ช้อยถูกยาวสุด/เท่า' if L[a] >= max(L[i] for i in range(5) if i != a) else ''
    print(f"{n}: {len(q['stem'].split())} คำ · เฉลย {'ABCDE'[a]} · ช้อย {L}{warn}")
    Q[str(n)] = q
def save(Q, path):
    json.dump(Q, open(R + path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', path, len(Q))
