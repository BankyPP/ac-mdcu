// node kit78/dump_st.js <DIR> [OUT]  → ทุกข้อ OSCE/MEQ ของวอร์ด {key: {kind, ไฟล์, ทุกช่อง}} · key = set|ro|orig (ซ้ำ → #2, #3 ตามลำดับในคลัง) แบบเดียวกับ parts/station_explain
const fs=require('fs'),path=require('path'),vm=require('vm');const R=path.join(__dirname,'..'),D=process.argv[2]||'data_subspe',OUT=process.argv[3]||'/tmp/st_'+D.replace(/\W+/g,'_')+'.json';const num=f=>parseInt(f.match(/\d+/));
const out={};for(const [kind,re,ov] of [['osce',/^osce_b\d+\.js$/,['osce_opinions.js']],['meq',/^meq_b\d+\.js$/,['meq_fixes.js','meq_opinions.js']]]){const QB=[],run=f=>vm.runInNewContext(fs.readFileSync(path.join(R,D,f),'utf8'),{QB,console});
 const L=fs.readdirSync(path.join(R,D));L.filter(f=>re.test(f)).sort((a,b)=>num(a)-num(b)).forEach(run);ov.concat(kind+'_explain.js').forEach(f=>{if(L.includes(f))run(f);});const n={};
 for(const q of QB){if(q.notice)continue;const b=q.set+'|'+(q.ro||'')+'|'+q.orig;n[b]=(n[b]||0)+1;out[(kind==='meq'?'MEQ:':'')+(n[b]>1?b+'#'+n[b]:b)]=Object.assign({kind},q);}}
fs.writeFileSync(OUT,JSON.stringify(out));console.log(Object.keys(out).length,'ข้อ →',OUT);
