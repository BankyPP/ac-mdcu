#!/usr/bin/env node
/* dump สำหรับ "เติม" High-yield เดิม: node kit78/hydump2.js <dir> <MCQ> <outdir> <live.json จาก dump.js>
   ต่อ tag: ส่วน NEW = ข้อที่ยังไม่อยู่ในสรุป (ละเอียด) · ส่วน OLD = ข้อที่อยู่แล้ว จัดตาม section (สั้น ใช้เทียบว่าคำตอบในสรุปยังตรงเว็บ) */
const {load,items,plain}=require('../tools/sumlib');const fs=require('fs');
const [dir,type,outd,live]=process.argv.slice(2);const W=load(dir),all=items(W,type),ex=JSON.parse(fs.readFileSync(live));
const T=(s,n)=>{s=plain(s||'').replace(/\s+/g,' ').trim();return s.length>n?s.slice(0,n)+'…':s;};
const by={};all.forEach(o=>by[o.key]=o);const E=k=>ex[k]||ex[k.replace(/@p\d+|~\d+/g,'')]||{};
const tot=[];W.SUMM[type].forEach(s=>{const mine=all.filter(o=>o.tags.includes(s.tag)),cov=new Set();s.groups.forEach(g=>g.sections.forEach(x=>x.members.forEach(m=>cov.add(m))));
 const nw=mine.filter(o=>!cov.has(o.key)),L=[`# tag "${s.tag}" ไฟล์ ${s._file} · NEW ${nw.length} · ทั้งหมด ${mine.length}`,'','## NEW'];
 nw.forEach(o=>{const q=o.q,e=E(o.key);L.push(`[${o.key}] ${T(q.stem,420)}\n → ${T(q.opts[q.ans],160)} | อื่น: ${q.opts.filter((x,j)=>j!==q.ans).map(x=>T(x,40)).join(' / ')}\n คีย์: ${T(e.key||q.key,110)}\n เหตุผล: ${T(e.why||q.why,520)}\n ความเห็น: ${T(e.opinion||q.opinion,230)}\n`);});
 L.push('## OLD (ตาม section เดิม)');s.groups.forEach(g=>g.sections.forEach(x=>{L.push(`### ${x.id} — ${x.title}`);x.members.forEach(m=>{const o=by[m];if(!o)return L.push(`[${m}] ไม่มีในคลังแล้ว`);const q=o.q;L.push(`[${m}] ${T(q.stem,110)} → ${T(q.opts[q.ans],90)}`);});}));
 const f=s._file.replace('sum_mcq_','').replace('.js','');fs.writeFileSync(`${outd}/${f}.txt`,L.join('\n'));tot.push([f,nw.length,mine.length,L.join('\n').length]);});
tot.sort((a,b)=>b[1]-a[1]).forEach(t=>console.log(t.join('\t')));
