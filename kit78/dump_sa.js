// node kit78/dump_sa.js data_obgyn /tmp/sa.json → short answer (q.sa) ทุกข้อ: key ระดับข้อ = set|ro|orig[@p][~n] · ข้อย่อย = key#1
const fs=require('fs'),vm=require('vm');const {load,items}=require('../tools/sumlib');const D=process.argv[2];const W=load(D);const O={};
const src=fs.readFileSync(D+'/meq_opinions.js','utf8');const O2=JSON.parse(src.match(/const O=(\{[\s\S]*?\});/)[1]);const oc={};
items(W,'MEQ').filter(o=>o.q.sa).forEach(o=>{const k=o.key.replace(/#\d+$/,'');const b=o.q.set+'|'+(o.q.ro||'')+'|'+o.q.orig;
 if(!O[k]){oc[b]=(oc[b]||0)+1;const ob=oc[b]>1?b+'#'+oc[b]:b;O[k]={stem:o.q.stem,gray:o.q.gray,interp:o.q.interp,approach:o.q.approach,trap:o.q.trap,summary:o.q.summary,opinion:o.q.opinion||O2[ob]||O2[b]||'',mnemonic:o.q.mnemonic,variants:o.q.variants||[],subs:[]};}
 const s=o.s;O[k].subs.push({key:o.key,q:s.q,marks:s.marks,rubric:s.rubric,filekey:s.key,ans:s.ans,exp:s.exp,flag:s.flag,points:s.points});});
fs.writeFileSync(process.argv[3],JSON.stringify(O,null,1));console.log(Object.keys(O).length,'ข้อ');
