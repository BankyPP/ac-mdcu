"""helper สร้างข้อ Unit L34 Craniofacial Anomalies and Cleft Lip and Palate แบบ 78/Gen Sx (ต้นแบบ L26/L28) — ไฟล์สไลด์เดียว (36 หน้า · ไม่มีลายมือ)
from l34_common import mk, save · mk(Q, n, pages, stem=…, opts=[…], interp=…, why=…, wrong={…}, trap=…, summary=[…], opinion=…, mnemonic=…, guide=…, variants=[…])
pages = เลขหน้าสไลด์ (int) · ans/tags จาก parts/L34_orig.json (PLAN) · notes/kimg/src จาก parts/notes_L34_pages.py · ห้ามใช้หน้า 1 (ปก)"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'parts')
from notes_L34_pages import PG
O = {q['n']: q for q in json.load(open(R + 'parts/L34_orig.json', encoding='utf-8'))['QB']}
PLAN = json.load(open(R + 'parts/PLAN_L34.json', encoding='utf-8'))['qs']
def notes(pages):
    out = []
    for p in pages:
        t, im, hw = PG[p]
        out.append(f'สไลด์หน้า {p} — ตัวพิมพ์: {t}')
        if im: out.append(f'รูปในสไลด์หน้า {p}: {im}')
        out.append(f'ลายมือ/ไฮไลต์หน้า {p}: {hw}')
    out.append('สัญลักษณ์คณะ: ไม่มีสัญลักษณ์ที่พิมพ์มากับสไลด์ (ดาว/สามเหลี่ยม/วงกลม) และไม่มีกากบาท → ถือเป็นหน้าสำคัญทุกหน้า · สไลด์ชุดนี้ทำใหม่ ไม่มีลายมือหรือไฮไลต์ทั้งชุด')
    return '<br>'.join(out)
def src(pages):
    kinds = 'ตัวพิมพ์' + (' + รูป' if any(not PG[p][1].endswith('ไม่มีรูป') for p in pages) else '') + ' · ไม่มีลายมือ/ไฮไลต์'
    return f'L34 Craniofacial Anomalies and Cleft Lip and Palate · สไลด์หน้า {", ".join(map(str, pages))} · ไม่มีสัญลักษณ์คณะ · {kinds}'
def mk(Q, n, pages, **f):
    o = O[n]
    assert 1 not in pages and sorted(pages) == sorted(set(pages)), (n, 'หน้า 1 = ปก')
    assert set(pages) <= set(PLAN[str(n)]['pages']) | {36}, (n, 'หน้าไม่ตรงแผน', pages, PLAN[str(n)]['pages'])
    assert len(f['opts']) == 5
    q = {'stem': f['stem'], 'opts': f['opts'], 'ans': o['ans'], 'notes': notes(pages),
         'kimg': [f'l34_p{p}' for p in pages], 'src': src(pages), 'tags': o['tags']}
    for k in ('interp', 'why', 'wrong', 'trap', 'summary', 'opinion', 'mnemonic', 'guide', 'variants'):
        q[k] = f[k]
    a = o['ans']; L = [len(x) for x in q['opts']]
    warn = '  ⚠ ช้อยถูกยาวสุด/เท่า' if L[a] >= max(L[i] for i in range(5) if i != a) else ''
    print(f"{n}: {len(q['stem'].split())} คำ · เฉลย {'ABCDE'[a]} · ช้อย {L}{warn}")
    Q[str(n)] = q
def save(Q, path):
    json.dump(Q, open(R + path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', path, len(Q))
