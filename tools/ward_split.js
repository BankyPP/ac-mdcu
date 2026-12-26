/* build_site.py (website build) → node tools/ward_split.js <outdir> <base> <ward.js>
   Runs one ward's data script and writes two JSON files the page loads on demand (9 Nov 2026):
     <base>.json    = everything the ward home needs: questions without their explanations, Unit/MEQ/OSCE banks, tags, topics …
     <base>_x.json  = explanations of every MCQ/Unit question (aligned by position) + Round I/O, textbooks, High-yield summaries, OSCE refs
   The ward home shows after <base>.json; every other page of the ward waits for <base>_x.json (it starts loading right after).
   Prints the ward's question counts (WCOUNT) as JSON. */
const vm=require("vm"),fs=require("fs"),path=require("path");
const [out,base,src]=process.argv.slice(2);
const c={WARDS:{},IMGS:{},console};vm.createContext(c);
vm.runInContext(fs.readFileSync(src,"utf8"),c,{filename:src});
const ids=Object.keys(c.WARDS);if(ids.length!==1)throw new Error("expected one ward in "+src+", got "+ids);
const id=ids[0],W=c.WARDS[id];
const cnt={MCQ:(W.QB||[]).filter(q=>!q.notice).length,MEQ:(W.MQ||[]).length,OSCE:(W.OS||[]).length,
  unit:(W.UNIT||[]).filter(x=>x&&x.id&&Array.isArray(x.QB)&&!x.tab).reduce((a,L)=>a+L.QB.length,0)};
/* shown only after a question is answered (explanation / key panel) */
const HQ=["summary","wrong","why","notes","variants","opinion","interp","trap","gray","guide","mnemonic"];
const XK=["HYP","IO","TXT","SUMM","HY","OSREF"];
const strip=q=>{if(!q||typeof q!=="object")return 0;const h={};let n=0;for(const k of HQ)if(k in q){h[k]=q[k];delete q[k];n++;}return n?h:0;};
const XQ=(W.QB||[]).map(strip),XU=(W.UNIT||[]).map(L=>L&&Array.isArray(L.QB)?L.QB.map(strip):0);
const X={};for(const k of XK)if(k in W){X[k]=W[k];delete W[k];}
fs.writeFileSync(path.join(out,base+".json"),JSON.stringify(W));
/* 22 Dec 2026 (iPad freezes): explanations are no longer one big file — <base>_x.json keeps only Round I/O, textbooks, summaries, OSCE refs;
   old-exam explanations go in pieces of CH questions (<base>_q<k>.json, aligned by position from o), each Unit chapter in its own file
   (<base>_u<i>.json). A question page loads only the piece it shows (site/app.js qxNeed) and keeps a few; pages that need every explanation load all. */
fs.writeFileSync(path.join(out,base+"_x.json"),JSON.stringify(X));
const CH=50,man={q:[],u:[]};
for(let o=0;o<XQ.length;o+=CH){const part=XQ.slice(o,o+CH);if(!part.some(Boolean))continue;const fn=base+"_q"+(o/CH)+".json";fs.writeFileSync(path.join(out,fn),JSON.stringify({o,QB:part}));man.q.push([fn,o,part.length]);}
XU.forEach((a,i)=>{if(!a||!a.some(Boolean))return;const fn=base+"_u"+i+".json";fs.writeFileSync(path.join(out,fn),JSON.stringify({i,U:a}));man.u.push([fn,i]);});
console.log(JSON.stringify(man));
console.log(JSON.stringify({[id]:cnt}));
