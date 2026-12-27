"""ชุดเขียนโจทย์ Unit R04 (OSCE + MEQ (2)) ของแท็บ MEQ / OSCE — ผู้ใช้สั่ง 27 ธ.ค. 2026
Q(n, pages, types, tags, stem, [ช้อยถูก, ผิด1..4], interp, why, [อธิบายผิด1..4], trap, [summary], opinion, mnemonic, guide, [variants], img=, imgNote=, imgFull=)
ช้อยถูกเขียนไว้ตัวแรกเสมอ → สคริปต์วางตำแหน่งให้ (กระจาย A–E เท่ากัน) · {K} ในข้อความ = ตัวอักษรของคำตอบ
build: python3 parts/r04/build.py → data_subspe/unit_R04-OSCE.js, unit_R04-MEQ.js"""
import re,random
class Bank:
    def __init__(s,tab): s.tab=tab; s.Q={}
    def __call__(s,n,pages,types,tags,stem,opts,interp,why,wrong,trap,summary,opinion,mnemonic,guide,variants,img=None,imgNote=None,imgFull=None):
        assert n not in s.Q,n
        blk=(n-1)//10; r=random.Random(f'{s.tab}{blk}'); seq=[0,1,2,3,4]*2; r.shuffle(seq); a=seq[(n-1)%10]
        w=[1,2,3,4]; random.Random(f'{s.tab}o{n}').shuffle(w); order=w[:a]+[0]+w[a:]
        L='ABCDE'; K=L[a]; f=lambda t:t.replace('{K}',K)
        q=dict(n=n,stem=stem,opts=[opts[i] for i in order],ans=a,xt=types if isinstance(types,list) else [types],tags=tags,pages=pages,
          interp=f(interp),why=f(why),wrong={L[j]:f(wrong[i-1]) for j,i in enumerate(order) if i},trap=f(trap),summary=[f(x) for x in summary],opinion=f(opinion),mnemonic=mnemonic,guide=guide,variants=[f(x) for x in variants])
        if img: q['img']=img
        if imgNote: q['imgNote']=imgNote
        if imgFull: q['imgFull']=imgFull
        q['_ord']=[L[j] for i in range(1,5) for j,o in enumerate(order) if o==i]; q['_f']=f
        s.Q[n]=q
