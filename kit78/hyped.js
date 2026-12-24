#!/usr/bin/env node
/* dump กระชับสำหรับเขียน High-yield (วอร์ดไหนก็ได้): node kit78/hyped.js <dir> <MCQ|OSCE> "<tag>" [ไฟล์ออก] · ไม่ใส่ tag = นับจำนวนต่อ tag */
const {load,items,plain}=require('../tools/sumlib');const fs=require('fs');
const [dir,type,tag,out]=process.argv.slice(2);const W=load(dir);let all=items(W,type);
if(!tag){const c={};all.forEach(o=>o.tags.forEach(t=>{(c[t]=c[t]||[0,new Set()])[0]++;c[t][1].add(o.rot)}));Object.entries(c).sort((a,b)=>b[1][0]-a[1][0]).forEach(([t,v])=>console.log(t,v[0],'items',v[1].size,'rot'));process.exit();}
let ex={};try{ex=JSON.parse(fs.readFileSync('/tmp/live_ped.json','utf8'))}catch(e){}
const cut=(s,n)=>{s=plain(s||'').replace(/\s+/g,' ').trim();return s.length>n?s.slice(0,n)+'…':s;};
const mine=all.filter(o=>o.tags.includes(tag)),L=[];let last=null;
mine.forEach((o,i)=>{const q=o.q;if(type==='MCQ'){const e=ex[o.key]||{},diff=/⚠/.test(plain(q.notes||'')+plain(q.flag||''))||/ต่างจากคีย์/.test(plain(q.opinion||'')+plain(e.opinion||''));
  L.push(`[${o.key}] ${cut(q.stem,380)}\n → ${cut(q.opts[q.ans],160)} | อื่น: ${q.opts.filter((x,j)=>j!==q.ans).map(x=>cut(x,32)).join(' / ')}${q.key?'\n คีย์ไฟล์: '+cut(q.key,90):''}${diff?'\n ⚠ '+cut(e.opinion||q.opinion,260):''}\n เหตุผล: ${cut(e.why||q.why,250)}`);return;}
 if(q!==last){last=q;L.push(`=== ${q.set} ${q.ro} ${q.orig} — ${cut(q.title,140)}\nStem: ${cut(q.stem,600)}\nกับดัก: ${cut(q.trap,260)}\nopinion: ${cut(q.opinion,200)}${q.flag?'\nflag: '+cut(q.flag,160):''}`);}
 L.push(`[${o.key}] ${cut(o.s.q,140)} (${o.s.marks})\n ตอบ: ${cut(o.s.ans,650)}`);});
const s=`# ${type} ${tag} · ${mine.length} items\n`+L.join('\n\n');out?fs.writeFileSync(out,s):console.log(s);if(out)console.log(tag,mine.length,s.length);
