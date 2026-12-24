#!/usr/bin/env node
/* Check the Phase 2 high-yield summary files of one ward + exam type.
   node tools/sumcheck.js <ward dir> <MCQ|MEQ|OSCE> [tag]   (MEQ files with style:"case"|"sa" are checked against that style's items only)
   - structure of every SUMM entry (tag, title, groups → sections with id/title/members)
   - every member key exists in the Service round · section ids unique within a topic
   - coverage: every item tagged <tag> appears in at least one section of that tag's summary (missing items are listed)
   - text rules: no "ข้อ"+digit (the site rewrites those) · no tables
   Ends with "bad N" — 0 = ok. Topics without a summary file are only reported (the site lists their items automatically). */
const {load,items}=require('./sumlib');
const [dir,typeA,only]=process.argv.slice(2);const type=String(typeA||'').toUpperCase();
if(!dir||!['MCQ','MEQ','OSCE'].includes(type)){console.log('usage: node tools/sumcheck.js <ward dir> <MCQ|MEQ|OSCE> [tag]');process.exit(1);}
const STYS=(require('./sumlib').wardCfg(dir).meqStyles||[['case'],['sa']]).map(x=>x[0]);
const W=load(dir),its=items(W,type),byKey={};let bad=0;const err=m=>{bad++;console.log('  ✗ '+m);};
const dupK={};its.forEach(o=>{if(byKey[o.key])dupK[o.key]=1;byKey[o.key]=o;});
Object.keys(dupK).forEach(k=>err(`duplicate item key in the bank: ${k} (two questions share set|ro|orig — give one a distinct orig)`));
if(type==='MEQ')W.MQ.filter(q=>q.noTag).forEach(q=>err(`${q.hk}: ยังไม่มีใน meq_tags.js (MT.T) — ใส่แบบข้อ + tag medical`));
/* สรุป MEQ 2 มุมมอง (vw "x" แบบข้อ / "m" เรื่อง medical, ไฟล์ meq_hy_*.js → tools/osce2meq.js): ตรวจเนื้อหาของทุกเรื่อง + ครบทุกข้อในทั้งสองมุมมอง */
if(type==='MEQ'){(W._hyBad||[]).forEach(m=>err(`meq_hy: member not a MEQ item — ${m}`));Object.values(W.SUMM.MEQS||{}).forEach(x=>{['asked','pattern','flow','kw'].forEach(f=>{if(!Array.isArray(x[f])||!x[f].length)err(`${x.id} needs ${f}[]`);});
  const txt=JSON.stringify(Object.assign({},x,{members:0}));if(/ข้อ\s*\d/.test(txt))err(`${x.id}: has "ข้อ"+number`);if(/<table/i.test(txt))err(`${x.id}: tables not allowed`);});}
W.SUMM[type].filter(s=>s.vw&&(!only||s.tag===only)).forEach(s=>{const tg=o=>s.vw==='x'?(o.xt||[]):o.tags,cov=new Set();
  s.groups.forEach(g=>g.sections.forEach(id=>{const x=W.SUMM.MEQS[id];if(!x)return err(`${s.tag}: no section ${id}`);x.members.forEach(m=>{if(byKey[m]&&tg(byKey[m]).includes(s.tag))cov.add(m);});}));
  const mine=its.filter(o=>tg(o).includes(s.tag)),miss=mine.filter(o=>!cov.has(o.key));
  console.log(`[${s.vw}] ${s.tag}: ${s.groups.length} groups · covers ${mine.length-miss.length}/${mine.length}`);if(miss.length)err(`${miss.length} items not in any section: ${miss.map(o=>o.key).join(' , ')}`);});
const dzCov=new Set();
const S=W.SUMM[type].filter(s=>!s.vw&&(!only||s.tag===only)),seenTag={};
S.forEach(s=>{console.log(`${s._file}: tag "${s.tag}"`);
  if(!s.tag||!s.title||!Array.isArray(s.groups))return err('needs tag, title and groups[]');
  const tk=s.tag+'|'+(s.style||'');if(s.style&&!STYS.includes(s.style))err('style must be one of '+STYS.join(' / '));
  if(seenTag[tk])err(`tag "${s.tag}"${s.style?' style '+s.style:''} also in ${seenTag[tk]}`);seenTag[tk]=s._file;
  const ids=new Set(),cov=new Set();let nsec=0;
  s.groups.forEach((g,gi)=>{if(!g.title||!Array.isArray(g.sections)||!g.sections.length)err(`group ${gi+1} needs title and sections[]`);
    (g.sections||[]).forEach(x=>{nsec++;const where=`section "${x.title||x.id}"`;
      if(!x.id||!x.title)err(`${where} needs id and title`);if(ids.has(x.id))err(`${where}: id "${x.id}" repeated`);ids.add(x.id);
      if(!Array.isArray(x.members)||!x.members.length)err(`${where} has no members`);
      (x.members||[]).forEach(m=>{if(!byKey[m])err(`${where}: member "${m}" is not in the Service round`);else if(s.style&&byKey[m].sty!==s.style)err(`${where}: member "${m}" is ${byKey[m].sty} but this file is style ${s.style}`);else cov.add(m);});
      ['asked','pattern'].forEach(f=>{if(!Array.isArray(x[f])||!x[f].length)err(`${where} needs ${f}[]`);});
      ['flow','kw','ddx','pearls'].forEach(f=>{if(x[f]!==undefined&&!Array.isArray(x[f]))err(`${where}: ${f} must be an array`);});
      if(type==='OSCE'||s.style==='case')['flow','kw'].forEach(f=>{if(!Array.isArray(x[f])||!x[f].length)err(`${where} needs ${f}[] (${type==='OSCE'?'OSCE':'MEQ case'})`);});
      const txt=[x.trend,...(x.asked||[]),...(x.flow||[]),...(x.pattern||[]),...(x.kw||[]),...(x.ddx||[]),...(x.pearls||[])].join(' ');
      if(/ข้อ\s*\d/.test(txt))err(`${where}: has "ข้อ"+number — say เคส / ข้อย่อย / the rotation instead`);
      if(/<table/i.test(txt))err(`${where}: tables not allowed — use bullets`);});});
  if(s.dz){s.groups.forEach(g=>g.sections.forEach(x=>{if(!x.ov||!x.ov.ask||!x.ov.ans)err(`section "${x.title}" needs ov:{ask,ans}`);}));cov.forEach(k=>dzCov.add(k));console.log(`  ${s.groups.length} groups · ${nsec} โรค · ${cov.size} ข้อย่อย`);return;}
  const mine=its.filter(o=>o.tags.includes(s.tag)&&(!s.style||o.sty===s.style)),miss=mine.filter(o=>!cov.has(o.key));
  console.log(`  ${s.groups.length} groups · ${nsec} sections · covers ${mine.length-miss.length}/${mine.length} tagged items`);
  if(miss.length)err(`${miss.length} tagged items not in any section: ${miss.map(o=>o.key).join(' , ')}`);});
if(!only&&W.SUMM[type].some(x=>x.dz)){const L=its.filter(o=>o.sty==='case'),m=L.filter(o=>!dzCov.has(o.key));console.log(`Case รายโรค: covers ${L.length-m.length}/${L.length}`);if(m.length)err(`${m.length} case items not in any disease: ${m.map(o=>o.key).join(' , ')}`);}
if(!only){const have=new Set(W.SUMM[type].map(s=>s.tag)),c={};its.forEach(o=>o.tags.forEach(t=>c[t]=(c[t]||0)+1));
  const todo=Object.keys(c).filter(t=>!have.has(t));if(todo.length)console.log(`no summary yet (site lists their items automatically): ${todo.map(t=>t+' ('+c[t]+')').join(', ')}`);}
console.log('bad '+bad);process.exit(bad?1:0);
