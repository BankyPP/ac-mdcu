// node parts/asm_ob7579.js → ข้อสอบเก่า OB-GYN MDCU79 C/D + 75 B/D (1 ม.ค. 2027) · รันซ้ำได้ ไม่แตะชุดเดิม
// MCQ: parts/ob7579/*.json → data_obgyn/data_b7.js + topics.js / tags.js / dups.js · MEQ/OSCE: parts/ob7579/st/*.json → meq_b18+ / osce_b4+ + station_short + mdups.js
// กลุ่มข้อคล้าย: parts/dups_ob7579.json {mcq:[[key…]], st:[["MEQ:set|ro|orig"…]], none_mcq, none_st}
const fs=require("fs"),vm=require("vm"),P=__dirname+"/ob7579/",D=__dirname+"/../data_obgyn/";const rd=f=>JSON.parse(fs.readFileSync(f,"utf8"));
const MINE=/^"(MDCU(79\|Ro[CD]|75\|Ro[BD])\||short ans รวม\|\|K\d)/,mine=k=>MINE.test('"'+k);
const G=rd(__dirname+"/dups_ob7579.json");
/* ---------- MCQ ---------- */
let all=[];["79C","79D","75B","75D"].forEach(o=>{let a=[];fs.readdirSync(P).filter(f=>f.startsWith(o+"_")&&f.endsWith(".json")).sort().forEach(f=>a=a.concat(rd(P+f)));
  const O=rd(P+"order.json")[o];if(O){const M=new Map(a.map(q=>[q.orig,q]));const miss=O.filter(x=>!M.has(x)),ex=a.filter(q=>!O.includes(q.orig));if(miss.length||ex.length)console.log("⚠",o,"ขาด",miss.join(", "),"เกิน",ex.map(q=>q.orig).join(", "));a=O.filter(x=>M.has(x)).map(x=>M.get(x));}all=all.concat(a);});
const TOP={},TAG={},K=q=>q.set+"|"+q.ro+"|"+q.orig;
const out=all.map(q=>{const k=K(q);if(TOP[k])throw "dup key "+k;TOP[k]=q.tp;TAG[k]=q.tg;const o={...q};delete o.tp;delete o.tg;if(Array.isArray(o.img)&&o.img.length===1)o.img=o.img[0];return o;});
fs.writeFileSync(D+"data_b7.js","/* OB-GYN MDCU79 RoC/RoD + MDCU75 RoB/RoD MCQ — สร้างจาก parts/ob7579 ด้วย parts/asm_ob7579.js ; "+out.length+" ข้อ (เฉลยอยู่ใน parts/explain/data_obgyn/zq79C*, zq79D*, zq75*) */\nQB.push(\n"+out.map(o=>"  "+JSON.stringify(o)).join(",\n")+"\n);\n");
const add=(f,obj)=>{let s=fs.readFileSync(D+f,"utf8").split("\n").filter(l=>!MINE.test(l)).join("\n");s=s.replace(/,?\n\};\s*$/,",\n"+Object.entries(obj).map(([k,v])=>JSON.stringify(k)+":"+JSON.stringify(v)).join(",\n")+"\n};\n");fs.writeFileSync(D+f,s);};
add("topics.js",TOP);add("tags.js",TAG);
const merge=(W0,groups,ok)=>{let g0=W0.map(g=>g.filter(k=>!ok.mine(k))).filter(g=>g.length>1);groups.forEach(g=>{g.forEach(k=>{if(!ok.has(k))throw "unknown key "+k;});if(g.length<2)return;const h=g0.filter(x=>x.some(k=>g.includes(k)));g0=g0.filter(x=>!h.includes(x));g0.push([...new Set([].concat(...h,g))]);});return g0;};
const W={};new Function("W",fs.readFileSync(D+"dups.js","utf8"))(W);const S=new Set();
fs.readdirSync(D).filter(f=>/^data_b\d+\.js$/.test(f)).forEach(f=>{const QB=[];vm.runInNewContext(fs.readFileSync(D+f,"utf8"),{QB,console});QB.forEach(q=>S.add(q.set+"|"+(q.ro||"")+"|"+q.orig));});
const d0=merge(W.DUP,G.mcq,{mine,has:k=>S.has(k)});
const ds=fs.readFileSync(D+"dups.js","utf8");fs.writeFileSync(D+"dups.js",ds.slice(0,ds.indexOf("W.DUP="))+"W.DUP=[\n"+d0.map(g=>JSON.stringify(g)).join(",\n")+"\n];\n");
console.log("MCQ",out.length,"ข้อ · dup",d0.length);
/* ---------- MEQ / OSCE ---------- */
const FILES=rd(P+"st_order.json");const SH=__dirname+"/station_short/data_obgyn.json",LG=__dirname+"/station_short/_long.json";const sh=rd(SH),lg=rd(LG);
Object.keys(sh).forEach(k=>{if(mine(k.replace(/^MEQ:/,""))||(k.startsWith("MDCU79|RoB")))delete sh[k];});lg.data_obgyn=(lg.data_obgyn||[]).filter(k=>!(mine(k.replace(/^MEQ:/,""))||k.startsWith("MDCU79|RoB")));
for(const [f,src] of Object.entries(FILES)){let qb=[];src.forEach(n=>{if(!fs.existsSync(P+"st/"+n+".json")){console.log("⚠ ยังไม่มี",n);return;}const d=rd(P+"st/"+n+".json");if(d.kind==="meq")d.qb.forEach(q=>q.parts.forEach(p=>(p.subs||[]).forEach(s=>delete s.crit)));qb=qb.concat(d.qb);Object.assign(sh,d.short);lg.data_obgyn.push(...d.long);});
  if(!qb.length)continue;fs.writeFileSync(D+f,"/* OB-GYN "+[...new Set(qb.map(q=>q.set+" "+q.ro))].join(", ")+" — สร้างจาก parts/ob7579/st/"+src.join(", ")+" ด้วย parts/asm_ob7579.js ; "+qb.length+" ข้อ */\nQB.push(\n"+qb.map(q=>JSON.stringify(q)).join(",\n")+"\n);\n");console.log(f,qb.length);}
const J0=o=>JSON.stringify(o,null,1).replace(/\n +/g,"\n");fs.writeFileSync(SH,J0(sh));fs.writeFileSync(LG,J0(lg));
const num=f=>+f.replace(/\D/g,""),U={},ids=new Set(),my=new Set();
for(const [p,a] of [["meq","MQ"],["osce","OS"]]){const QB=[],s={},n={};fs.readdirSync(D).filter(f=>new RegExp("^"+p+"_b\\d+\\.js$").test(f)).sort((x,y)=>num(x)-num(y)).forEach(f=>vm.runInNewContext(fs.readFileSync(D+f,"utf8"),{QB,console}));
  for(const q of QB){if(q.notice)continue;let u=q.ukey||[a,q.set,q.file,q.page,q.orig].join("|");if(s[u])u+="#"+(++s[u]);else s[u]=1;const b=q.set+"|"+(q.ro||"")+"|"+q.orig;n[b]=(n[b]||0)+1;U[(a==="MQ"?"MEQ:":"")+(n[b]>1?b+"#"+n[b]:b)]=u;ids.add(u);if(mine(b)||(a==="OS"&&b.startsWith("MDCU79|RoB")))my.add(u);}}
const W2={};const ms=fs.readFileSync(D+"mdups.js","utf8");new Function("W",ms)(W2);
const gs=G.st.map(g=>g.map(k=>{if(!U[k])throw "unknown st key "+k;return U[k];}));
const m0=merge(W2.MDUP,gs,{mine:u=>my.has(u),has:u=>ids.has(u)});
fs.writeFileSync(D+"mdups.js",ms.slice(0,ms.indexOf("W.MDUP="))+"W.MDUP=[\n"+m0.map(g=>JSON.stringify(g)).join(",\n")+"\n];\n");
fs.writeFileSync("/tmp/st_uid.json",JSON.stringify(U));console.log("MDUP",m0.length);
