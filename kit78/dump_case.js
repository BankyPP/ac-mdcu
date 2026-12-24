// node kit78/dump_case.js data_obgyn /tmp/case.json → MEQ แบบเคส (ไม่ใช่ short answer) ทุกเคส: key = set|ro|orig[@p] · ข้อย่อย = key#n
const fs=require('fs');const {load,items}=require('../tools/sumlib');const D=process.argv[2];const W=load(D);const O={};
const O2=JSON.parse(fs.readFileSync(D+'/meq_opinions.js','utf8').match(/const O=(\{[\s\S]*?\});/)[1]);
items(W,'MEQ').filter(o=>!o.q.sa).forEach(o=>{const k=o.key.replace(/#\d+$/,''),q=o.q,s=o.s;
 O[k]=O[k]||{stem:q.stem,interp:q.interp,approach:q.approach,trap:q.trap,summary:q.summary,mnemonic:q.mnemonic||'',variants:q.variants||[],opinion:q.opinion||O2[q.set+'|'+(q.ro||'')+'|'+q.orig]||'',subs:[]};
 O[k].subs.push({key:o.key,q:s.q,filekey:s.key,ans:s.ans,exp:s.exp,flag:s.flag})});
fs.writeFileSync(process.argv[3],JSON.stringify(O,null,1));console.log(Object.keys(O).length,'เคส');
