#!/usr/bin/env python3
"""โจทย์ที่มีรูป: ให้อ่านรูปเอง (ผู้ใช้สั่ง 26 ธ.ค. 2026 · ทวทว) — parts/imgstem/<dir ที่แทน / ด้วย _>.json → <dir>/imgstem.js
python3 tools/imgstem_build.py           สร้างทุกวอร์ดที่มีไฟล์
แต่ละรายการ: b = QB|MQ|OS|OSU|UNIT · k = คีย์ความคืบหน้าเดิม (ukey) · c = ลำดับที่เท่าไรของคีย์นั้น · UNIT ใช้ id + n
  old→new = ข้อความในโจทย์ที่เปลี่ยน · note = คำใต้รูปก่อนตอบ (ไม่บอกคำอ่านรูป) · full = คำอ่านรูปเต็ม แสดงใต้รูปหลังเห็นเฉลย · subs = {ลำดับข้อย่อย:[old,new]} · img = รูปที่ครอปแล้ว · rx = {ช่องเฉลย:[[old,new]]} แก้ถ้อยคำเฉลยที่อ้างโจทย์เดิม
คีย์ความคืบหน้าเดิมคงไว้ทุกข้อ (ข้อที่เคยทำแล้วไม่หาย) · หาไม่เจอ/ข้อความเดิมเปลี่ยน = เว็บจับได้ตอน build ด้วย W.IMGSTEM_BAD"""
import glob, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = r'''/* สร้างจาก parts/imgstem ด้วย tools/imgstem_build.py — อย่าแก้ไฟล์นี้ด้วยมือ */
const X=%s;
const S=x=>x==null?"":String(x),key=(b,q)=>q.ukey||(b==="QB"?[q.set,q.ro,q.file,q.page,q.orig,(q.stem||"").slice(0,48)].join("|"):(b==="MQ"?"MQ|":"OS|")+q.set+"|"+q.file+"|"+q.page+"|"+q.orig);
const M={},bad=[];for(const b of ["QB","MQ","OS","OSU"]){const c={};M[b]=new Map();(W[b]||[]).forEach(q=>{const k=key(b,q);c[k]=(c[k]||0)+1;M[b].set(k+"#"+c[k],[q,k]);});}
for(const e of X){let q,k;if(e.b==="UNIT"){const l=(W.UNIT||[]).find(u=>u.id===e.id);q=l&&l.QB.find((z,i)=>(z.n||i+1)===e.n);}else [q,k]=M[e.b].get(e.k+"#"+e.c)||[];
  if(!q){bad.push(e.k||e.id+" "+e.n);continue;}
  if(e.old!=null){if(!S(q.stem).includes(e.old)){bad.push("stem: "+(e.k||e.id+" "+e.n));continue;}if(e.b==="QB")q.ukey=k;q.stem=q.stem.replace(e.old,()=>e.new).replace(/^\s+|\s+$/g,"");}
  if(e.subs){const L=q.parts?q.parts.flatMap(p=>p.subs||[]):q.subs||[];for(const i in e.subs){const s=L[i],[o,n]=e.subs[i];if(!s||!S(s.q).includes(o)){bad.push("sub: "+e.k);continue;}s.q=s.q.replace(o,()=>n);}}
  for(const k in e.rx||{})for(const [o,n] of e.rx[k]){if(!S(q[k]).includes(o)){bad.push(k+": "+(e.k||e.id+" "+e.n));continue;}q[k]=q[k].replace(o,()=>n);}
  if(e.note)q.imgNote=e.note;if(e.full)q.imgFull=e.full;if(e.img)q.img=e.img;}
if(bad.length){W.IMGSTEM_BAD=bad;if(typeof process!=="undefined"&&process.stderr)throw new Error("imgstem: หาข้อไม่เจอหรือโจทย์เดิมเปลี่ยน → "+bad.join(" · "));}
'''
for f in sorted(glob.glob(os.path.join(R, 'parts/imgstem/*.json'))):
    d = os.path.basename(f)[:-5]; d = 'si/' + d[3:] if d.startswith('si_') else d
    X = json.load(open(f, encoding='utf-8'))
    open(os.path.join(R, d, 'imgstem.js'), 'w', encoding='utf-8').write(JS % json.dumps(X, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    print(d, len(X), 'ข้อ')
