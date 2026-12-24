// node parts/asm_ob7677.js → data_obgyn/data_b6.js จาก parts/ob7677/*.json (76/77 MCQ) + เติม topics.js / tags.js / dups.js (รันซ้ำได้ ไม่แตะชุดเดิม)
const fs=require("fs"),P=__dirname+"/ob7677/",D=__dirname+"/../data_obgyn/";
const ORD=["77A","77B","77C","77D","76A","76B","76C","76D"];let all=[];
ORD.forEach(o=>fs.readdirSync(P).filter(f=>f.startsWith(o+"_")).sort().forEach(f=>all=all.concat(JSON.parse(fs.readFileSync(P+f,"utf8")))));
const TOP={},TAG={},K=q=>q.set+"|"+q.ro+"|"+q.orig;
const out=all.map(q=>{const k=K(q);if(TOP[k])throw "dup key "+k;TOP[k]=q.tp;TAG[k]=q.tg;const o={...q};delete o.tp;delete o.tg;return o;});
fs.writeFileSync(D+"data_b6.js","/* OB-GYN MDCU76–77 MCQ — สร้างจาก parts/ob7677 ด้วย parts/asm_ob7677.js ; "+out.length+" ข้อ (เฉลยอยู่ใน parts/explain/data_obgyn/zq77*, zq76*) */\nQB.push(\n"+out.map(o=>"  "+JSON.stringify(o)).join(",\n")+"\n);\n");
const MINE=/^"MDCU7[67]\|/;
const add=(f,obj)=>{let s=fs.readFileSync(D+f,"utf8").split("\n").filter(l=>!MINE.test(l)).join("\n");s=s.replace(/,?\n\};\s*$/,",\n"+Object.entries(obj).map(([k,v])=>JSON.stringify(k)+":"+JSON.stringify(v)).join(",\n")+"\n};\n");fs.writeFileSync(D+f,s);};
add("topics.js",TOP);add("tags.js",TAG);
global.W={};eval(fs.readFileSync(D+"dups.js","utf8"));const G=JSON.parse(fs.readFileSync(P+"../dups_ob7677.json","utf8"));
let g0=W.DUP.map(g=>g.filter(k=>!/^MDCU7[67]\|/.test(k))).filter(g=>g.length>1);
const old=new Set();for(let i=1;i<=5;i++){global.QB=[];eval(fs.readFileSync(D+"data_b"+i+".js","utf8"));QB.forEach(q=>old.add(q.set+"|"+(q.ro||"")+"|"+q.orig));}Object.keys(TOP).forEach(k=>old.add(k));
G.forEach(g=>{g.forEach(k=>{if(!old.has(k))throw "unknown key "+k;});const h=g0.filter(x=>x.some(k=>g.includes(k)));g0=g0.filter(x=>!h.includes(x));g0.push([...new Set([].concat(...h,g))]);});
fs.writeFileSync(D+"dups.js",fs.readFileSync(D+"dups.js","utf8").split("\n")[0]+"\nW.DUP=[\n"+g0.map(g=>JSON.stringify(g)).join(",\n")+"\n];\n");
console.log("76/77",out.length,"ข้อ · dup",g0.length);
