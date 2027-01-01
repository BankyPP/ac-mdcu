// node parts/asm_ob6573.js 73A 72A …  → ข้อสอบเก่า OB-GYN MDCU65–73 MCQ จากไฟล์ 02.7 (เริ่ม 1 ม.ค. 2027) · รันซ้ำได้ · ไม่ใส่ชื่อชุด = ทุกชุดใน parts/ob6573/done.json
// parts/ob6573/<ชุด>_<หน้า>.json (orig P<หน้า>-<ลำดับ>) → เลขข้อ 1..N ต่อชุด → data_obgyn/data_b8.js (73) … b16 (65) + topics/tags/dups · แก้ key ใน parts/explain/data_obgyn/zq<ชื่อ>.json ให้ตรง
// กลุ่มข้อคล้าย: parts/ob6573/dups/*.json (key เป็น P…) + parts/ob6573/dups_extra.json (key เป็นเลขข้อจริง)
const fs=require("fs"),vm=require("vm"),P=__dirname+"/ob6573/",D=__dirname+"/../data_obgyn/",X=__dirname+"/explain/data_obgyn/";const rd=f=>JSON.parse(fs.readFileSync(f,"utf8"));
const MINE=/^"MDCU(6[5-9]|7[0-3])\|/,mine=k=>MINE.test('"'+k);
const DF=P+"done.json",done=new Set(fs.existsSync(DF)?rd(DF):[]);process.argv.slice(2).forEach(x=>done.add(x));fs.writeFileSync(DF,JSON.stringify([...done].sort().reverse()));
const FILE={73:8,72:9,71:10,70:11,69:12,68:13,67:14,66:15,65:16},MAP={},TOP={},TAG={},Y={};
[...done].sort((a,b)=>b.slice(0,2)-a.slice(0,2)||a.localeCompare(b)).forEach(o=>{let a=[];const F=fs.readdirSync(P).filter(f=>f.startsWith(o+"_")&&f.endsWith(".json")).sort();F.forEach(f=>a=a.concat(rd(P+f)));
  a.sort((x,y)=>x.orig.localeCompare(y.orig));const seen=new Set();
  a=a.map((q,i)=>{const k0=q.set+"|"+q.ro+"|"+q.orig,k=q.set+"|"+q.ro+"|"+(i+1);if(seen.has(k0))throw "dup "+k0;seen.add(k0);MAP[k0]=k;TOP[k]=q.tp;TAG[k]=q.tg;const r={...q,orig:String(i+1)};delete r.tp;delete r.tg;if(Array.isArray(r.img)&&r.img.length===1)r.img=r.img[0];return r;});
  (Y[o.slice(0,2)]=Y[o.slice(0,2)]||[]).push(...a);
  F.forEach(f=>{const z=X+"zq"+f,e=rd(z),n={};for(const k in e)n[MAP[k]||k]=e[k];fs.writeFileSync(z,JSON.stringify(n,null,1));});console.log(o,a.length,"ข้อ",F.join(" "));});
for(const y in Y)fs.writeFileSync(D+"data_b"+FILE[y]+".js","/* OB-GYN MDCU"+y+" MCQ — สร้างจาก parts/ob6573 ด้วย parts/asm_ob6573.js ; "+Y[y].length+" ข้อ (เฉลยอยู่ใน parts/explain/data_obgyn/zq"+y+"*) */\nQB.push(\n"+Y[y].map(o=>"  "+JSON.stringify(o)).join(",\n")+"\n);\n");
const add=(f,obj)=>{let s=fs.readFileSync(D+f,"utf8").split("\n").filter(l=>!MINE.test(l)).join("\n");s=s.replace(/,?\n\};\s*$/,",\n"+Object.entries(obj).map(([k,v])=>JSON.stringify(k)+":"+JSON.stringify(v)).join(",\n")+"\n};\n");fs.writeFileSync(D+f,s);};
add("topics.js",TOP);add("tags.js",TAG);
const S=new Set();fs.readdirSync(D).filter(f=>/^data_b\d+\.js$/.test(f)).forEach(f=>{const QB=[];vm.runInNewContext(fs.readFileSync(D+f,"utf8"),{QB,console});QB.forEach(q=>S.add(q.set+"|"+(q.ro||"")+"|"+q.orig));});
let G=[];const DD=P+"dups/";if(fs.existsSync(DD))fs.readdirSync(DD).sort().forEach(f=>{if(done.has(f.split("_")[0]))G.push(...rd(DD+f));});if(fs.existsSync(P+"dups_extra.json"))G.push(...rd(P+"dups_extra.json"));
G=G.map(g=>[...new Set((Array.isArray(g)?g:[g]).map(k=>MAP[k]||k))]);const bad=new Set();G=G.map(g=>g.filter(k=>S.has(k)||(bad.add(k),0)));if(bad.size)console.log("⚠ ไม่รู้จัก key",[...bad].slice(0,20).join(" · "));
// กลุ่มเดิม (ก่อนลงปี 73–65) อยู่ใน dups_base.json · ข้อใหม่เข้ากลุ่มเดิมเมื่อคู่ของมันอยู่ในกลุ่มเดียว · คร่อมหลายกลุ่ม = แยกเป็นกลุ่มของตัวเอง (เว็บรองรับข้อเดียวอยู่หลายกลุ่ม) ไม่รวมกลุ่มต่อ ๆ กันจนคนละเรื่อง
const BASE=rd(P+"dups_base.json"),g0=BASE.map(g=>[...g]),own=[];
G.forEach(g=>{if(g.length<2)return;const old=g.filter(k=>!mine(k)),nw=g.filter(mine),h=old.length?BASE.map((x,i)=>[x,i]).filter(([x])=>old.every(k=>x.includes(k))):[];
  if(h.length)h.forEach(([,i])=>nw.forEach(k=>{if(!g0[i].includes(k))g0[i].push(k);}));else own.push(g);});
own.forEach(g=>{if(!g0.some(x=>g.every(k=>x.includes(k))))g0.push(g);});
const ds=fs.readFileSync(D+"dups.js","utf8");fs.writeFileSync(D+"dups.js",ds.slice(0,ds.indexOf("W.DUP="))+"W.DUP=[\n"+g0.map(g=>JSON.stringify(g)).join(",\n")+"\n];\n");
const inG=new Set(g0.flat());fs.writeFileSync("/tmp/nodup6573.json",JSON.stringify(Object.values(MAP).filter(k=>!inG.has(k))));
console.log("รวม",Object.values(Y).flat().length,"ข้อ · กลุ่มข้อคล้าย",g0.length,"· ใหญ่สุด",Math.max(...g0.map(g=>g.length)),"· ไม่มีคู่",JSON.parse(fs.readFileSync("/tmp/nodup6573.json")).length);
