// node parts/asm_ob66os.js 69C 69B …  → OSCE เก่า OB-GYN MDCU66–69 (ไฟล์ OALL) → data_obgyn/osce_b9.js (69) b10 (68) b11 (67) b12 (66) + station_short + mdups.js · รันซ้ำได้ ไม่แตะชุดเดิม
// ชุดที่ใส่แล้วจดใน parts/ob66os/done.json · กลุ่มข้อคล้าย parts/ob66os/dups/*.json + dups_extra.json (key "SET|Ro|orig")
const fs=require("fs"),vm=require("vm"),P=__dirname+"/ob66os/",D=__dirname+"/../data_obgyn/";const rd=f=>JSON.parse(fs.readFileSync(f,"utf8"));
const MINE=/^MDCU6[6-9]\|/,mine=k=>MINE.test(k);
const done=new Set(fs.existsSync(P+"done.json")?rd(P+"done.json"):[]);process.argv.slice(2).forEach(x=>done.add(x));
for(const s of [...done])for(const n of [1,2])if(!fs.existsSync(P+"st/"+s+"_"+n+".json"))throw "ยังไม่มี "+s+"_"+n;
fs.writeFileSync(P+"done.json",JSON.stringify([...done]));
const SRC={"osce_b9.js":["69A","69B","69C"],"osce_b10.js":["68X","68B","68C"],"osce_b11.js":["67X","67B","67Y","67D"],"osce_b12.js":["66X","66C","66D"]};
const FILES={};for(const [f,a] of Object.entries(SRC))FILES[f]=a.filter(s=>done.has(s)).flatMap(s=>[s+"_1",s+"_2"]);
let GS=[];fs.readdirSync(P+"dups").sort().forEach(f=>{if(done.has(f.split("_")[0]))GS.push(...rd(P+"dups/"+f));});if(fs.existsSync(P+"dups_extra.json"))GS.push(...rd(P+"dups_extra.json"));
const merge=(W0,groups,ok)=>{let g0=W0.map(g=>g.filter(k=>!ok.mine(k))).filter(g=>g.length>1);groups.forEach(g=>{if(g.length<2)return;const h=g0.filter(x=>x.some(k=>g.includes(k)));g0=g0.filter(x=>!h.includes(x));g0.push([...new Set([].concat(...h,g))]);});return g0;};
/* ---------- MEQ / OSCE ---------- */
const SH=__dirname+"/station_short/data_obgyn.json",LG=__dirname+"/station_short/_long.json";const sh=rd(SH),lg=rd(LG);
Object.keys(sh).forEach(k=>{if(mine(k))delete sh[k];});lg.data_obgyn=(lg.data_obgyn||[]).filter(k=>!mine(k));
for(const [f,src] of Object.entries(FILES)){let qb=[];src.forEach(n=>{if(!fs.existsSync(P+"st/"+n+".json")){console.log("⚠ ยังไม่มี",n);return;}const d=rd(P+"st/"+n+".json");if(d.kind==="meq")d.qb.forEach(q=>q.parts.forEach(p=>(p.subs||[]).forEach(s=>delete s.crit)));qb=qb.concat(d.qb);Object.assign(sh,d.short);lg.data_obgyn.push(...d.long);});
  if(!qb.length)continue;fs.writeFileSync(D+f,"/* OB-GYN "+[...new Set(qb.map(q=>q.set+" "+q.ro))].join(", ")+" — สร้างจาก parts/ob66os/st/"+src.join(", ")+" ด้วย parts/asm_ob66os.js ; "+qb.length+" ข้อ */\nQB.push(\n"+qb.map(q=>JSON.stringify(q)).join(",\n")+"\n);\n");console.log(f,qb.length);}
const J0=o=>JSON.stringify(o,null,1).replace(/\n +/g,"\n");fs.writeFileSync(SH,J0(sh));fs.writeFileSync(LG,J0(lg));
const num=f=>+f.replace(/\D/g,""),U={},ids=new Set(),my=new Set();
for(const [p,a] of [["meq","MQ"],["osce","OS"]]){const QB=[],s={},n={};fs.readdirSync(D).filter(f=>new RegExp("^"+p+"_b\\d+\\.js$").test(f)).sort((x,y)=>num(x)-num(y)).forEach(f=>vm.runInNewContext(fs.readFileSync(D+f,"utf8"),{QB,console}));
  for(const q of QB){if(q.notice)continue;let u=q.ukey||[a,q.set,q.file,q.page,q.orig].join("|");if(s[u])u+="#"+(++s[u]);else s[u]=1;const b=q.set+"|"+(q.ro||"")+"|"+q.orig;n[b]=(n[b]||0)+1;U[(a==="MQ"?"MEQ:":"")+(n[b]>1?b+"#"+n[b]:b)]=u;ids.add(u);if(a==="OS"&&mine(b))my.add(u);}}
const W2={};const ms=fs.readFileSync(D+"mdups.js","utf8");new Function("W",ms)(W2);
const un=new Set(),gs=GS.map(g=>g.filter(k=>U[k]||(un.add(k),0)).map(k=>U[k]));if(un.size)console.log("⚠ ไม่รู้จัก key",[...un].join(" · "));
// กลุ่มเดิมล็อกใน mdups_base.json · ข้อใหม่เข้ากลุ่มเดิมเมื่อคู่ทั้งหมดอยู่ในกลุ่มเดียว ไม่งั้นแยกกลุ่มของตัวเอง (ไม่ต่อเป็นลูกโซ่)
const BASE=rd(P+"mdups_base.json"),m0=BASE.map(g=>[...g]),own=[];gs.forEach(g=>{if(g.length<2)return;const old=g.filter(u=>!my.has(u)),nw=g.filter(u=>my.has(u)),h=old.length?BASE.map((x,i)=>[x,i]).filter(([x])=>old.every(k=>x.includes(k))):[];if(h.length)h.forEach(([,i])=>nw.forEach(k=>{if(!m0[i].includes(k))m0[i].push(k);}));else own.push(g);});own.forEach(g=>{if(!m0.some(x=>g.every(k=>x.includes(k))))m0.push(g);});
fs.writeFileSync(D+"mdups.js",ms.slice(0,ms.indexOf("W.MDUP="))+"W.MDUP=[\n"+m0.map(g=>JSON.stringify(g)).join(",\n")+"\n];\n");
fs.writeFileSync("/tmp/st_uid.json",JSON.stringify(U));console.log("MDUP",m0.length);

const pair=new Set(m0.flat());const no=[...my].filter(u=>!pair.has(u));fs.writeFileSync("/tmp/nodup66os.json",JSON.stringify(no));console.log("สถานี",my.size,"· ไม่มีคู่",no.length);
