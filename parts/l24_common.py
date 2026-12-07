"""helper สร้างข้อ Unit L24 แบบ 78/Gen Sx (ต้นแบบ L28/L23)
from l24_common import mk, save · mk(Q, n, pages, stem=…, opts=[…], interp=…, why=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
pages = เลขหน้าสไลด์ (int) หรือ 'sN' = หน้าชีท · ans/tags จาก parts/L24_orig.json (กำหนดล่วงหน้าตาม PLAN) · notes/kimg/src สร้างจาก parts/notes_L24_pages.py"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'parts')
from notes_L24_pages import PG
O = {q['n']: q for q in json.load(open(R + 'parts/L24_orig.json', encoding='utf-8'))['QB']}
def key(p): return f'l24s_p{p[1:]}' if isinstance(p, str) else f'l24_p{p}'
def notes(pages):
    out = []
    for p in pages:
        t, im, hw = PG[p]
        if isinstance(p, str):
            N = p[1:]; out.append(f'ชีทหน้า {N} — ตัวพิมพ์: {t}')
            if im: out.append(f'รูปในชีทหน้า {N}: {im}')
            out.append(f'ลายมือ/ไฮไลต์ชีทหน้า {N}: {hw}')
        else:
            out.append(f'สไลด์หน้า {p} — ตัวพิมพ์: {t}')
            if im: out.append(f'รูปในสไลด์หน้า {p}: {im}')
            out.append(f'ลายมือ/ไฮไลต์หน้า {p}: {hw}')
    fac = any('สัญลักษณ์คณะ' in (PG[p][2] or '') for p in pages)
    out.append('สัญลักษณ์คณะ: ตามที่ระบุในลายมือ/ไฮไลต์ของหน้าข้างบน' if fac else 'สัญลักษณ์คณะ: ไม่มีในหน้าที่อ้าง')
    return '<br>'.join(out)
def src(pages):
    sl = [str(p) for p in pages if not isinstance(p, str)]
    sh = [p[1:] for p in pages if isinstance(p, str)]
    where = ' + '.join(x for x in [('สไลด์หน้า ' + ', '.join(sl)) if sl else '', ('ชีทหน้า ' + ', '.join(sh)) if sh else ''] if x)
    hw = any(not isinstance(p, str) and not PG[p][2].startswith('ไม่มีลายมือ') for p in pages)
    kinds = 'ตัวพิมพ์' + (' + ลายมือ/ไฮไลต์' if hw else '') + (' + รูป' if any(PG[p][1] for p in pages) else '')
    fac = any('สัญลักษณ์คณะ' in (PG[p][2] or '') for p in pages)
    return f'L24 Genitourinary tumors · {where} · {"มีสัญลักษณ์คณะ (ดู notes)" if fac else "ไม่มีสัญลักษณ์คณะ"} · {kinds}'
def mk(Q, n, pages, **f):
    o = O[n]
    assert len(f['opts']) == 5
    q = {'stem': f['stem'], 'opts': f['opts'], 'ans': o['ans'], 'notes': notes(pages),
         'kimg': [key(p) for p in pages], 'src': src(pages), 'tags': o['tags']}
    for k in ('interp', 'why', 'wrong', 'trap', 'summary', 'opinion', 'mnemonic', 'guide', 'variants'):
        q[k] = f[k]
    a = o['ans']; L = [len(x) for x in q['opts']]
    warn = '  ⚠ ช้อยถูกยาวสุด/เท่า' if L[a] >= max(L[i] for i in range(5) if i != a) else ''
    print(f"{n}: {len(q['stem'].split())} คำ · เฉลย {'ABCDE'[a]} · ช้อย {L}{warn}")
    Q[str(n)] = q
def save(Q, path):
    json.dump(Q, open(R + path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', path, len(Q))
