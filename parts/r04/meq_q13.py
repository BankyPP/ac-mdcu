# ข้อ 151–200 = ข้อมีรูปทั้งหมด (ผู้ใช้สั่ง 27 ธ.ค. 2026 17:54 → ขึ้นเว็บเป็น U251–U300) · เนื้อหาอยู่ใน pic_*.txt
# รูปแบบ pic_*.txt: "@n|หน้า|แบบข้อ|Tag|รูป|imgNote|imgFull" แล้วบรรทัด q โจทย์ · a ช้อยถูก · b c d e ช้อยผิด · i interp · y why · 1-4 อธิบาย b-e · t trap · s summary คั่น | · o opinion · m mnemonic · g guide · v variants คั่น | · *คำ* = ตัวหนา
import glob as _g,re as _r,os as _o
for _f in sorted(_g.glob('parts/r04/pic_*.txt')):
    for _b in _r.split(r'^@(?=\d)',open(_f,encoding='utf-8').read(),flags=_r.M)[1:]:
        _L=_b.strip().split('\n');_h=[_r.sub(r'\*([^*]+)\*',r'<b>\1</b>',x.strip()) for x in _L[0].split('|')];_d={}
        for _l in _L[1:]:
            if _l.strip():
                assert _l[1]==' ' and _l[0] not in _d,(_h[0],_l[:40]);_d[_l[0]]=_r.sub(r'\*([^*]+)\*',r'<b>\1</b>',_l[2:].strip())
        assert set('qabcdeiy1234tsomgv')==set(_d),(_h[0],set('qabcdeiy1234tsomgv')^set(_d))
        _s=lambda k:[x.strip() for x in _d[k].split('|')]
        Q(int(_h[0]),[int(x) for x in _h[1].split(',')],_h[2],[x.strip() for x in _h[3].split(',')],_d['q'],[_d[x] for x in 'abcde'],_d['i'],_d['y'],[_d[x] for x in '1234'],_d['t'],_s('s'),_d['o'],_d['m'],_d['g'],_s('v'),img='r04_q'+_h[4],imgNote=_h[5],imgFull=_h[6])
