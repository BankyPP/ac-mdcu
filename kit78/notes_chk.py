import json,sys,re,html
ok=1
for n in sys.argv[1:]:
    b=json.load(open(f'/home/claude/w/b/{n}.json'));o=json.load(open(f'/home/claude/w/out/{n}.json'));e=[]
    e+=[f'ขาด {k}' for k in b if k not in o]+[f'เกิน {k}' for k in o if k not in b]
    T=lambda s:re.sub('<[^>]+>','',s or '')
    for k,v in o.items():
        if k not in b or v=='OK': continue
        if v.startswith('SEG:'):
            if v.count('<b>')!=v.count('</b>') or re.search(r'<(?!/?(?:b|br|i|u|sub|sup)\b)',v) or re.search(r'ข้อ\s*\d{2,}',T(v)) or not re.match(r'SEG:(<b>)?ไฟล์',v): e.append(f'{k}: SEG รูปแบบผิด (<b> ไม่ปิด / < ดิบ / ข้อ NN / ไม่ขึ้นต้นด้วยหัวท่อน)')
            continue
        old=b[k]['notes'] or '';full=v.replace('{{GRAY}}',b[k].get('gray') or '')
        for i,x in enumerate(b[k].get('subs') or [],1): full=full.replace('{{KEY%d}}'%i,x.get('key') or '').replace('{{Q%d}}'%i,x.get('gray') or '')
        if re.search(r'\{\{(KEY|Q|BOOK)',full): e.append(f'{k}: placeholder เกินจำนวนข้อย่อย')
        if re.search(r'<(?!/?(?:b|br|i|u|sub|sup)\b)',v): e.append(f'{k}: มี < ดิบ/แท็กต้องห้าม')
        if v.count('<b>')!=v.count('</b>'): e.append(f'{k}: <b> ไม่ปิด')
        if re.search(r'ข้อ\s*\d{2,}',T(v)): e.append(f'{k}: "ข้อ NN" → ใช้ #NN')
        if len(T(full))<0.8*len(T(old)): e.append(f'{k}: สั้นกว่าเดิม ({len(T(full))} < {len(T(old))}) ของเดิมหายหรือเปล่า')
        for m in re.findall(r'\{\{IMG:[^}]+\}\}',old):
            if m not in v: e.append(f'{k}: {m} หาย')
        if 'ที่ปรับในเว็บ' in old and 'ที่ปรับในเว็บ' not in v: e.append(f'{k}: ที่ปรับในเว็บ หาย')
        if re.search(r'ตามข้อความ(ในไฟล์|ด้านบน|ในโพสต์)',v): e.append(f'{k}: ยังเขียน "ตามข้อความในไฟล์" → ใช้ {{{{GRAY}}}}')
    print(n,'PASS' if not e else 'FAIL',len(o),'ข้อ OK',sum(v=='OK' for v in o.values()));[print('  ',x) for x in e];ok&=not e
sys.exit(0 if ok else 1)
